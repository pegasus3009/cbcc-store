"""Offline G3.1 pack/HTTP/guard contract against a pinned CBCC checkout.
Real pack_install, packs, plugins_host, web_security, guard and selected main
functions; fixture config/auth/catalog/vault dependencies. No external calls.
"""
import ast
import asyncio
import hashlib
import io
import os
import re
import json
from urllib.parse import parse_qs, urlsplit
import shutil
import sys
import tempfile
import types
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response, JSONResponse, HTMLResponse
from starlette.routing import Route
from starlette.testclient import TestClient

import test_civi_gate as baseline
SOURCE = Path(os.environ.get("CIVI_GATE_CBCC_SERVER", "reference")).resolve()
CANDIDATE = Path(__file__).resolve().parents[1] / "candidate/cbcc.gate"
PIN = {
    "plugins_host.py":"e7f63c6f43b24147612b5e4ffadf8701607c5802",
    "pack_install.py":"738661175d24be081a685a6f41b6e7559f9f9edc",
    "packs.py":"c2da85513c6add766336e6a937f78e9a17d03c1d",
    "web_security.py":"593f28ee961cfa07822b210a6855d829b5db5357",
    "fastyaml.py":"7e733d08fb48e748697a49d865e3eb37aad0b823",
    "localefmt.py":"7b7d1def4d2c4c9840379b17064f551e793952f8",
    "turn_context.py":"79ec1c8579d3fef399ddcf91d997be97c12ff2ae",
    "kept.py":"194c02d71c137873e99ff0a3e43117cbb49c04e6",
    "lang_registry.py":"ec844f2517c9d141ae559aaae73520a5af68eb56",
    "main.py":"0efd40f8d525683be76ae5a0cb5e0585e27cacde",
}
GUARD_PIN={
    "plugin.py":"71b1a07190e572655b6c906e9050f38903b8373d",
    "plugin.yaml":"9126bcffbda848878302a3d79bb058908e76863a",
}
BASE = baseline.BASE
ROOT = baseline.g.ROOT
PID = "cbcc.gate"

def verified(path,expected):
    data=path.read_bytes()
    got=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    if got!=expected:
        raise AssertionError(f"Wrong CBCC pin: {path.name} {got} != {expected}")
    return data

def package(root=CANDIDATE):
    data=io.BytesIO()
    with zipfile.ZipFile(data,"w",zipfile.ZIP_DEFLATED) as z:
        for p in sorted(root.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                z.writestr(p.relative_to(root).as_posix(),p.read_bytes())
    return data.getvalue()

class RuntimeContract(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)/"fixture"
        self.state=self.root/"state"
        self.server=self.root/"server"
        self.server.mkdir(parents=True);self.state.mkdir()
        (self.root/"VERSION").write_text("0.708.0")
        for n,sha in PIN.items():
            (self.server/n).write_bytes(verified(SOURCE/n,sha))
        guard=self.root/"system/plugins/cbcc-an-toan";guard.mkdir(parents=True)
        for n,sha in GUARD_PIN.items():
            p=SOURCE.parent/"system/plugins/cbcc-an-toan"/n
            if not p.is_file():
                p=SOURCE/("cbcc_guard.py" if n=="plugin.py" else "cbcc_guard.yaml")
            (guard/n).write_bytes(verified(p,sha))
        p=patch.dict(sys.modules);p.start();self.addCleanup(p.stop)
        p=patch.dict(os.environ,{"JAVIS_KEPT_OFF":"1","JAVIS_ENABLE_USER_PLUGINS":"false",
                                      "CBCC_CIVI_GATE_STAGE_ROOT":"","CBCC_CIVI_GATE_STAGE_SESSION":""})
        p.start();self.addCleanup(p.stop)
        p=patch("socket.socket.connect",side_effect=AssertionError("external network forbidden"));p.start();self.addCleanup(p.stop)
        p=patch("socket.create_connection",side_effect=AssertionError("external network forbidden"));p.start();self.addCleanup(p.stop)
        self.cfg=types.SimpleNamespace(__file__=str(self.server/"config.py"),STATE_DIR=self.state,
            auth_enabled=lambda:True,gate_active=lambda:True,valid_session=lambda s:s=="owner-session",
            read_settings=lambda:{"domain":{"custom":"civi.test.example"}},touch_session=lambda *a:None,
            renew_session=lambda *_:False)
        def forbidden(*args,**kwargs):raise AssertionError("unexpected external connector/purge")
        sys.modules.update(config=self.cfg,mcp_catalog=types.SimpleNamespace(tat_ca=lambda:{},PERM_RANK={"readonly":0,"safe":1,"full":2}),
            core_off=types.SimpleNamespace(da_go=lambda _:set()),
            claude_secret_hook=types.SimpleNamespace(EXTRA_HOOKS=[]),
            pack_vault=types.SimpleNamespace(liet_ke=lambda _: {},ke_hoach_go=lambda _:{"xoa":[],"giu":[]},go=lambda _:{}),
            mcp_store=types.SimpleNamespace(list_connections=lambda:[]),
            purge=types.SimpleNamespace(purge_connection=forbidden),
            mcp_hub=types.SimpleNamespace(invalidate_cache=lambda:None))
        from importlib.util import spec_from_file_location,module_from_spec
        def load(n):
            spec=spec_from_file_location(n,self.server/(n+".py"))
            mod=module_from_spec(spec);sys.modules[n]=mod;spec.loader.exec_module(mod)
            return mod
        for n in ("kept","fastyaml","lang_registry","localefmt","turn_context","packs","plugins_host","pack_install","web_security"):
            load(n)
        self.host=sys.modules["plugins_host"];self.pack=sys.modules["pack_install"];self.packs=sys.modules["packs"]
        self.security=sys.modules["web_security"]
        # Selected functions execute unchanged except removal of app decorators.
        # No import of main application/engine/startup. Auth identity and token
        # verifier are explicit test doubles, not the live config/session store.
        tree=ast.parse((self.server/"main.py").read_text())
        wanted={"duong_dan_router","_auth_guard","_csrf_guard","_goi_plugin_http","plugin_http","plugin_well_known"}
        consts={"_AUTH_PUBLIC_EXACT","_AUTH_PUBLIC_PREFIX","_AUTH_LOCAL_EXACT"}
        nodes=[]
        for node in tree.body:
            if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)) and node.name in wanted:
                node.decorator_list=[];nodes.append(node)
            if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in consts for t in node.targets):
                nodes.append(node)
        self.assertEqual({n.name for n in nodes if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))},wanted)
        m=ast.Module(body=nodes,type_ignores=[])
        self.ns=dict(Request=Request,Response=Response,JSONResponse=JSONResponse,HTMLResponse=HTMLResponse,
            asyncio=asyncio,plugins_host=self.host,web_security=self.security,localefmt=sys.modules["localefmt"],
            cfgmod=self.cfg,_token_ok=lambda req,path:req.headers.get("authorization")=="Bearer fixture-api",
            _local_tool_call=lambda _:False,security_log=types.SimpleNamespace(client_ip=lambda _:"fixture"),
            _session_cookie=forbidden)
        exec(compile(ast.fix_missing_locations(m),str(self.server/"main.py"),"exec"),self.ns)
        async def ext(req):
            return await self.ns["plugin_http"](req,req.path_params["slug"],req.path_params.get("rest",""))
        async def well(req):
            return await self.ns["plugin_well_known"](req,req.path_params["rest"])
        app=Starlette(routes=[Route("/ext/{slug}",ext,methods=["GET","POST","DELETE"]),
            Route("/ext/{slug}/{rest:path}",ext,methods=["GET","POST","DELETE"]),
            Route("/.well-known/{rest:path}",well,methods=["GET"])])
        app.add_middleware(BaseHTTPMiddleware,dispatch=self.ns["_csrf_guard"])
        app.add_middleware(BaseHTTPMiddleware,dispatch=self.ns["_auth_guard"])
        self.http=TestClient(app,base_url=BASE);self.addCleanup(self.http.close)

    def preview(self):
        r=self.pack.soi(package(),"fixture.zip")
        self.assertTrue(r["ok"],r);self.assertEqual(r["tier"],"code")
        self.assertEqual(r["plugins"],["cbcc-gate"])
        self.assertEqual(r["py_files"],["plugins/cbcc-gate/plugin.py"])
        return r

    def install(self):
        r=self.preview()
        got=self.pack.cai(r["staging_id"],r["sha256"],enable=False)
        self.assertTrue(got["ok"],got);self.assertFalse(got["enabled"])
        return got

    def activate(self):
        self.assertTrue(self.pack.dat_bat_tat(PID,True)["ok"])
        self.host.invalidate()
        tr=self.host.tim_http("cbcc-gate","mcp","POST")
        self.assertIsNotNone(tr,self.host._load_all(None,scope_vault=False)["errors"])
        return tr[0].ctx

    def test_pack_requires_owner_consent_disabled_then_enabled(self):
        r=self.preview()
        self.assertFalse((self.packs.PACKS_DIR/PID).exists())
        self.assertFalse(self.pack.cai(r["staging_id"],"0"*64,enable=False)["ok"])
        self.assertFalse((self.packs.PACKS_DIR/PID).exists())
        got=self.pack.cai(r["staging_id"],r["sha256"],enable=False)
        self.assertTrue(got["ok"],got);self.assertFalse(got["enabled"])
        self.assertIsNone(self.host.tim_http("cbcc-gate","mcp","POST"))
        ctx=self.activate()
        self.assertEqual(ctx.source,"pack")
        self.assertEqual(ctx.state_dir,self.state)
        self.assertEqual(ctx.data_dir,self.state/"plugin-data/cbcc-gate")
        self.assertTrue(self.host.http_cong_khai(ROOT+"/mcp","POST"))
        self.assertTrue(self.host.http_khong_cookie(ROOT+"/mcp","POST"))
        self.assertFalse(self.host.http_cong_khai(ROOT+"/admin","POST"))
        self.assertFalse(self.host.http_khong_cookie(ROOT+"/admin","POST"))
        self.assertTrue(self.pack.dat_bat_tat(PID,False)["ok"])
        self.host.invalidate()
        self.assertIsNone(self.host.tim_http("cbcc-gate","mcp","POST"))

    def test_unconsented_pack_and_loose_plugin_never_load_routes(self):
        dest=self.packs.PACKS_DIR/PID
        shutil.copytree(CANDIDATE,dest)
        self.host.invalidate();self.packs.invalidate()
        self.assertIsNone(self.host.tim_http("cbcc-gate","mcp","POST"))
        self.assertIn("cbcc-gate",self.host._load_all(None,scope_vault=False)["errors"])
        shutil.rmtree(dest)
        loose=self.host.GLOBAL_DIR/"cbcc-gate"
        shutil.copytree(CANDIDATE/"plugins/cbcc-gate",loose)
        with patch.dict(os.environ,{"JAVIS_ENABLE_USER_PLUGINS":"true"}):
            self.packs.invalidate();self.host.invalidate()
            self.assertIsNone(self.host.tim_http("cbcc-gate","mcp","POST"))

    def test_signature_change_refuses_pack_code(self):
        self.install();self.activate()
        f=self.packs.PACKS_DIR/PID/"plugins/cbcc-gate/plugin.py"
        f.write_text(f.read_text()+"\n# hypothetical tampering\n")
        self.host.invalidate();self.packs.invalidate()
        self.assertIsNone(self.host.tim_http("cbcc-gate","mcp","POST"))
        self.assertIn("cbcc-gate",self.host._load_all(None,scope_vault=False)["errors"])

    def test_native_http_middleware_and_cookie_boundary(self):
        self.install();self.activate()
        r=self.http.get("/.well-known/oauth-protected-resource"+ROOT+"/mcp",
            headers={"X-Forwarded-Host":"evil.example"})
        self.assertEqual(r.status_code,200);self.assertEqual(r.json()["resource"],BASE+ROOT+"/mcp")
        self.assertEqual(self.http.post(ROOT+"/mcp",cookies={"javis_session":"owner-session"},
            headers={"Origin":"https://evil.example"},json={}).status_code,401)
        self.assertEqual(self.http.get(ROOT+"/").status_code,401)
        self.assertEqual(self.http.get(ROOT+"/",headers={"Authorization":"Bearer fixture-api"}).status_code,401)
        self.assertEqual(self.http.get(ROOT+"/",cookies={"javis_session":"owner-session"}).status_code,200)
        self.assertEqual(self.http.post(ROOT+"/admin",cookies={"javis_session":"owner-session"},
            headers={"Origin":"https://evil.example"},data={"action":"create_space","name":"fixture"}).status_code,403)
        self.assertEqual(self.http.post(ROOT+"/admin",cookies={"javis_session":"owner-session"},
            data={"action":"create_space","name":"fixture"}).status_code,403)
        self.assertEqual(self.http.post(ROOT+"/admin",cookies={"javis_session":"owner-session"},
            headers={"Origin":BASE},data={"action":"create_space","name":"fixture"},follow_redirects=False).status_code,303)
        self.assertEqual(self.http.get(ROOT+"/mcp").status_code,405)

    def test_oauth_simulated_chatgpt_and_claude_through_native_routes(self):
        self.install();ctx=self.activate()
        mod=sys.modules["javis_plugin_pack_cbcc_gate"]
        # Only fixture text and fixture owner session.
        with mod.db(ctx) as c:
            sid=mod.create_space(c,"Synthetic public")
            mod.publish(c,sid,"Fixture","Fictional public text")
        for redirect in (baseline.REDIR,baseline.CLAUDE):
            with self.subTest(redirect=redirect):
                res=self.http.post(ROOT+"/oauth/register",json={"redirect_uris":[redirect]})
                self.assertEqual(res.status_code,201)
                cid=res.json()["client_id"]
                q={"client_id":cid,"redirect_uri":redirect,"response_type":"code",
                    "code_challenge_method":"S256","code_challenge":mod.challenge(baseline.VER),
                    "resource":BASE+ROOT+"/mcp","state":"fixture-state"}
                self.assertEqual(self.http.get(ROOT+"/oauth/authorize",params=q).status_code,401)
                auth=self.http.get(ROOT+"/oauth/authorize",params=q,cookies={"javis_session":"owner-session"})
                self.assertEqual(auth.status_code,200)
                pending=re.search('name="pending" value="([^"]+)"',auth.text)[1]
                consent=self.http.post(ROOT+"/oauth/authorize",data={"pending":pending,"space":sid,
                    "permission":"read","decision":"allow"},cookies={"javis_session":"owner-session"},
                    headers={"Origin":BASE},follow_redirects=False)
                self.assertEqual(consent.status_code,303)
                parts=urlsplit(consent.headers["location"]);params=parse_qs(parts.query)
                self.assertEqual(parts.scheme+"://"+parts.netloc+parts.path,redirect)
                self.assertEqual(params["state"],["fixture-state"])
                token=self.http.post(ROOT+"/oauth/token",data={"grant_type":"authorization_code","client_id":cid,
                    "redirect_uri":redirect,"code":params["code"][0],"code_verifier":baseline.VER,
                    "resource":BASE+ROOT+"/mcp"})
                self.assertEqual(token.status_code,200)
                at=token.json()["access_token"]
                h={"Authorization":"Bearer "+at}
                request={"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"civi_public_list","arguments":{}}}
                payload=self.http.post(ROOT+"/mcp",json=request,headers=h)
                self.assertEqual(payload.status_code,200)
                self.assertIn("Fixture",payload.text)
                revoked=self.http.post(ROOT+"/oauth/revoke",data={"token":at,"client_id":cid})
                self.assertEqual(revoked.status_code,200)
                self.assertEqual(self.http.post(ROOT+"/mcp",json=request,headers=h).status_code,401)

    def test_real_guard_pre_hook_blocks_full_and_secret_file(self):
        self.install();self.activate()
        brain=self.root/"brains"/"fixture";brain.mkdir(parents=True)
        (brain/"secret.md").write_text("---\nmuc_do: mat\n---\nSynthetic restricted text")
        # Actual bundled plugin and hooks, with exact source. No AI call.
        called=[]
        async def fake(args):
            called.append(args);return "fixture ok"
        wrapped=self.host.wrap_with_hooks("javis_task",fake,"auto",str(brain))
        result=asyncio.run(wrapped({"op":"create","mode":"full"}))
        self.assertIn("ERROR:",result);self.assertEqual(called,[])
        self.assertEqual(asyncio.run(wrapped({"op":"create","mode":"auto"})),"fixture ok")
        guarded=self.host.wrap_with_hooks("javis_read_file",fake,"auto",str(brain))
        result=asyncio.run(guarded({"path":"secret.md"}))
        self.assertIn("ERROR:",result);self.assertEqual(len(called),1)

    def test_uninstall_preserves_fixture_data_and_removes_endpoint(self):
        self.install();ctx=self.activate()
        state=ctx.data_dir/"synthetic.txt";state.write_text("synthetic checkpoint")
        r=asyncio.run(self.pack.go(PID,purge_data=False))
        self.assertTrue(r["ok"],r);self.assertEqual(r["errors"],[])
        self.assertTrue(state.is_file())
        self.assertIsNone(self.host.tim_http("cbcc-gate","mcp","POST"))
        self.assertNotIn(PID,self.pack.doc_so())
        self.assertFalse((self.packs.PACKS_DIR/PID).exists())

if __name__=="__main__":
    unittest.main()
