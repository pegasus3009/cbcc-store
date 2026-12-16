import importlib.util
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from starlette.applications import Starlette
from starlette.routing import Route
from starlette.testclient import TestClient

P=Path(__file__).resolve().parents[1]/"candidate/cbcc.gate/plugins/cbcc-gate/plugin.py"
spec=importlib.util.spec_from_file_location("pilot",P)
g=importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
BASE="https://civi.test.example"
MCP=BASE+g.ROOT+"/mcp"
REDIR="https://chatgpt.com/connector_platform_oauth_redirect"
CLAUDE="https://claude.ai/api/mcp/auth_callback"
VER="a"*43

class Ctx:
    def __init__(self,d):
        self.source="pack"
        self.data_dir=Path(d)
        self.routes=[]
        self.well={}
    def register_http(self,path,handler,methods=("GET",),public=False,no_cookie=False):
        self.routes.append((g.ROOT+"/"+path,handler,methods,public,no_cookie))
    def register_well_known(self,name,handler):
        self.well[name]=handler

class Gate(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.ctx=Ctx(self.tmp.name)
        root=Path(self.tmp.name)/"fakeapp"
        (root/"server").mkdir(parents=True)
        (root/"VERSION").write_text("0.708.0")
        self.version=root/"VERSION"
        self.cfg=types.SimpleNamespace(__file__=str(root/"server/config.py"),auth_enabled=lambda:True,valid_session=lambda token: token=="owner-session",read_settings=lambda:{"domain":{"custom":"civi.test.example"}})
        old=sys.modules.get("config")
        sys.modules["config"]=self.cfg
        self.addCleanup(lambda:sys.modules.pop("config",None) if old is None else sys.modules.__setitem__("config",old))
        with g.db(self.ctx) as c:
            self.a=g.create_space(c,"Public A")
            self.b=g.create_space(c,"Public B")
            self.ia=g.publish(c,self.a,"A","fixture A")
            self.ib=g.publish(c,self.b,"B","fixture B")
        g.register(self.ctx)
        routes=[]
        for path,fn,methods,public,no_cookie in self.ctx.routes:
            import inspect
            def wrap(fn):
                async def endpoint(req):
                    r=fn(req,self.ctx)
                    return await r if inspect.isawaitable(r) else r
                return endpoint
            routes.append(Route(path,wrap(fn),methods=list(methods)))
        for name,fn in self.ctx.well.items():
            routes.append(Route("/.well-known/"+name+"/{tail:path}",wrap(fn)))
        self.http=TestClient(Starlette(routes=routes),base_url=BASE)
        self.addCleanup(self.http.close)
    def issue(self,space=None,permission="read",uri=REDIR):
        cl=g.register_client(self.ctx,{"redirect_uris":[uri]})["client_id"]
        q={"client_id":cl,"redirect_uri":uri,"response_type":"code","code_challenge_method":"S256","code_challenge":g.challenge(VER),"state":"s","resource":MCP,"scope":"civi"}
        pid,_,_=g.begin(self.ctx,q,"owner-session",BASE)
        url=g.consent(self.ctx,pid,"owner-session",space or self.a,permission,True,BASE)
        parsed=parse_qs(urlsplit(url).query)
        f={"grant_type":"authorization_code","client_id":cl,"redirect_uri":uri,"code_verifier":VER,"code":parsed["code"][0],"resource":MCP}
        return cl,g.exchange(self.ctx,f,BASE),f
    def call(self,tok,name,args=None):
        r=self.http.post(g.ROOT+"/mcp",headers={"Authorization":"Bearer "+tok},json={"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":name,"arguments":args or {}}})
        self.assertEqual(r.status_code,200)
        return r.json()["result"]
    def value(self,tok,name,args=None):
        return json.loads(self.call(tok,name,args)["content"][0]["text"])
    def test_metadata_pinned_and_unauthorized(self):
        h=self.http.get("/.well-known/oauth-protected-resource"+g.ROOT+"/mcp",headers={"X-Forwarded-Host":"evil.example"})
        self.assertEqual(h.json()["resource"],MCP)
        self.assertEqual(self.http.get("/.well-known/oauth-authorization-server"+g.ROOT).json()["issuer"],BASE+g.ROOT)
        r=self.http.post(g.ROOT+"/mcp",json={})
        self.assertEqual(r.status_code,401)
        self.assertIn("resource_metadata",r.headers["WWW-Authenticate"])
        self.assertEqual(self.http.get(g.ROOT+"/mcp").status_code,405)
    def test_version_and_password_fail_closed(self):
        self.version.write_text("0.732.0")
        self.assertEqual(self.http.post(g.ROOT+"/mcp",json={}).status_code,404)
        self.version.write_text("0.708.0")
        self.cfg.auth_enabled=lambda:False
        self.assertEqual(self.http.post(g.ROOT+"/mcp",json={}).status_code,404)
    def test_dcr_allowlist(self):
        for uri in ("https://chatgpt.com.evil.com/connector_platform_oauth_redirect","https://chatgpt.com@evil.com/connector_platform_oauth_redirect","http://claude.ai/api/mcp/auth_callback","https://chatgpt.com/any","https://claude.ai/api/mcp/auth_callback?x=1"):
            with self.subTest(uri=uri),self.assertRaises(g.Denied):
                g.register_client(self.ctx,{"redirect_uris":[uri]})
        self.assertEqual(g.provider(CLAUDE),"Claude")
        self.assertEqual(g.provider("https://chatgpt.com/connector/oauth/abc-123"),"ChatGPT")
    def test_pkce_resource_and_single_use(self):
        cl,t,f=self.issue()
        with self.assertRaises(g.Denied):g.exchange(self.ctx,f,BASE)
        self.assertNotIn(t["access_token"],g.path_for(self.ctx).read_bytes().decode("latin1"))
        self.assertNotIn(t["refresh_token"],g.path_for(self.ctx).read_bytes().decode("latin1"))
        with g.db(self.ctx) as c:
            self.assertIsNone(g.auth(c,t["access_token"],"https://different.example"))
    def test_wrong_pkce_and_csrf(self):
        cid=g.register_client(self.ctx,{"redirect_uris":[REDIR]})["client_id"]
        q={"client_id":cid,"redirect_uri":REDIR,"response_type":"code","code_challenge_method":"S256","code_challenge":g.challenge(VER),"resource":MCP}
        pid,_,_=g.begin(self.ctx,q,"owner-session",BASE)
        with self.assertRaises(g.Denied): g.consent(self.ctx,pid,"other",self.a,"read",True,BASE)
        code=parse_qs(urlsplit(g.consent(self.ctx,pid,"owner-session",self.a,"read",True,BASE)).query)["code"][0]
        f={"grant_type":"authorization_code","client_id":cid,"redirect_uri":REDIR,"code_verifier":"b"*43,"code":code}
        with self.assertRaises(g.Denied):g.exchange(self.ctx,f,BASE)
        f["code_verifier"]=VER;f["resource"]="https://evil.example/mcp"
        with self.assertRaises(g.Denied):g.exchange(self.ctx,f,BASE)
        r=self.http.post(g.ROOT+"/admin",cookies={"javis_session":"owner-session"},headers={"Origin":"https://evil.example"},data={"action":"create_space","name":"bad"})
        self.assertEqual(r.status_code,403)
    def test_access_isolation(self):
        _,a,_=self.issue(self.a);_,b,_=self.issue(self.b,uri=CLAUDE)
        tok=a["access_token"]
        self.assertEqual([x["title"] for x in self.value(tok,"civi_public_list")],["A"])
        self.assertEqual(self.value(tok,"civi_public_read",{"id":self.ia})["body"],"fixture A")
        self.assertTrue(self.call(tok,"civi_public_read",{"id":self.ib})["isError"])
        self.assertTrue(self.call(b["access_token"],"civi_public_read",{"id":self.ia})["isError"])
        self.assertTrue(self.call(tok,"civi_public_list",{"brain":"/tmp"})["isError"])
    def test_write_denial_tool_enforcement(self):
        _,t,_=self.issue()
        tok=t["access_token"]
        for bad in ("javis_chat_send","javis_terminal","javis_sync_setup","zalo_send_message","javis_chat_read","javis_brains","civi_request_submit"):
            self.assertTrue(self.call(tok,bad)["isError"])
        r=self.http.post(g.ROOT+"/mcp",headers={"Authorization":"Bearer "+tok},json={"jsonrpc":"2.0","id":1,"method":"tools/list"})
        self.assertNotIn("civi_request_submit",[x["name"] for x in r.json()["result"]["tools"]])
    def test_request_approval_and_result(self):
        _,t,_=self.issue(permission="submit")
        tok=t["access_token"]
        a={"title":"Draft","body":"Synthetic public question","idempotency_key":"fake-1"}
        r=self.value(tok,"civi_request_submit",a)
        self.assertEqual(r["status"],"pending")
        self.assertEqual(self.value(tok,"civi_request_submit",a)["id"],r["id"])
        self.assertTrue(self.call(tok,"civi_request_submit",{**a,"body":"different"})["isError"])
        g.admin_action(self.ctx,{"action":"release","id":r["id"],"confirm":"yes","result":"must not release before approval"})
        self.assertEqual(self.value(tok,"civi_request_status",{"id":r["id"]})["result"],"")
        g.admin_action(self.ctx,{"action":"approve","id":r["id"]})
        self.assertEqual(self.value(tok,"civi_request_status",{"id":r["id"]})["status"],"approved")
        g.admin_action(self.ctx,{"action":"release","id":r["id"],"confirm":"yes","result":"public demo result"})
        self.assertEqual(self.value(tok,"civi_request_status",{"id":r["id"]})["result"],"public demo result")
        _,t2,_=self.issue(permission="submit")
        self.assertTrue(self.call(t2["access_token"],"civi_request_status",{"id":r["id"]})["isError"])
    def test_refresh_rotation_replay_and_revocation(self):
        cl,t,_=self.issue()
        f={"grant_type":"refresh_token","client_id":cl,"refresh_token":t["refresh_token"],"resource":MCP}
        new=g.exchange(self.ctx,f,BASE)
        with self.assertRaises(g.Denied):g.exchange(self.ctx,f,BASE)
        with g.db(self.ctx) as c:self.assertIsNone(g.auth(c,new["access_token"],BASE))
        cl,t,_=self.issue()
        g.revoke(self.ctx,t["access_token"],cl)
        with g.db(self.ctx) as c:self.assertIsNone(g.auth(c,t["access_token"],BASE))
    def test_space_disable_and_publication_rules(self):
        _,t,_=self.issue()
        with self.assertRaises(g.Denied):
            g.admin_action(self.ctx,{"action":"publish","space":self.a,"title":"not confirmed","body":"demo"})
        with self.assertRaises(g.Denied):
            g.admin_action(self.ctx,{"action":"publish","space":self.a,"title":"demo","body":"muc_do: mat\nsecret","confirm":"yes"})
        g.admin_action(self.ctx,{"action":"disable_space","id":self.a})
        with g.db(self.ctx) as c:self.assertIsNone(g.auth(c,t["access_token"],BASE))
    def test_admin_requires_real_session_and_origin(self):
        p=g.ROOT+"/"
        self.assertEqual(self.http.get(p).status_code,403)
        self.assertEqual(self.http.get(p,cookies={"javis_session":"owner-session"}).status_code,200)
        r=self.http.post(g.ROOT+"/admin",cookies={"javis_session":"invalid"},headers={"Origin":BASE},data={"action":"create_space","name":"bad"})
        self.assertEqual(r.status_code,403)
    def test_http_oauth_full_roundtrip(self):
        r=self.http.post(g.ROOT+"/oauth/register",json={"redirect_uris":[CLAUDE]})
        self.assertEqual(r.status_code,201)
        cid=r.json()["client_id"]
        params={"client_id":cid,"redirect_uri":CLAUDE,"response_type":"code","code_challenge_method":"S256","code_challenge":g.challenge(VER),"resource":MCP,"state":"abc"}
        self.assertEqual(self.http.get(g.ROOT+"/oauth/authorize",params=params).status_code,401)
        r=self.http.get(g.ROOT+"/oauth/authorize",params=params,cookies={"javis_session":"owner-session"})
        self.assertEqual(r.status_code,200)
        import re
        pid=re.search('name="pending" value="([^"]+)"',r.text)[1]
        f={"pending":pid,"space":self.a,"permission":"read","decision":"allow"}
        r=self.http.post(g.ROOT+"/oauth/authorize",data=f,cookies={"javis_session":"owner-session"},headers={"Origin":BASE},follow_redirects=False)
        self.assertEqual(r.status_code,303)
        q=parse_qs(urlsplit(r.headers["location"]).query)
        self.assertEqual(q["iss"],[BASE+g.ROOT])
        self.assertEqual(q["state"],["abc"])
        r=self.http.post(g.ROOT+"/oauth/token",data={"grant_type":"authorization_code","client_id":cid,"redirect_uri":CLAUDE,"code":q["code"][0],"code_verifier":VER,"resource":MCP})
        self.assertEqual(r.status_code,200)
        tok=r.json()["access_token"]
        self.assertEqual(self.value(tok,"civi_status")["workspace"],"Public A")
    def test_bad_json_notification_and_size(self):
        _,t,_=self.issue(permission="submit")
        h={"Authorization":"Bearer "+t["access_token"],"Content-Type":"application/json"}
        self.assertEqual(self.http.post(g.ROOT+"/mcp",headers=h,content=b"x"*33000).status_code,400)
        self.assertEqual(self.http.post(g.ROOT+"/mcp",headers=h,content=b'{"jsonrpc":"2.0","jsonrpc":"2.0"}').status_code,400)
        r=self.http.post(g.ROOT+"/mcp",headers=h,json={"jsonrpc":"2.0","method":"tools/call","params":{"name":"civi_request_submit","arguments":{"title":"foo","body":"bar","idempotency_key":"n"}}})
        self.assertEqual(r.status_code,202)
        with g.db(self.ctx) as c:self.assertEqual(g.row(c,"SELECT COUNT(*) n FROM requests")["n"],0)
if __name__=="__main__":
    unittest.main(verbosity=2)
