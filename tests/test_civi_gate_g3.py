"""G3 offline contract test against exact CBCC OS 0.708.0 core sources.
Set CIVI_GATE_CBCC_SERVER to the server directory of the pinned checkout.
Only selected queue methods are loaded; engine, plugin registry and sessions are fixture doubles.
"""
import ast
import asyncio
import hashlib
import os
import sqlite3
import sys
import threading
import types
import unittest
from pathlib import Path
from unittest.mock import patch

import test_civi_gate as baseline
g = baseline.g
SHA = {
    "tasks.py": "88e6015172613f255bede5f7eb21c12b442224f9",
    "task_store.py": "7502178d5f2d2c66ac6867a858c35d9297843582",
    "team_migration.py": "9b9408460561443e25b95c1566db37c11c355ede",
}
SOURCE = Path(os.getenv("CIVI_GATE_CBCC_SERVER", "reference"))

def load_core():
    for name, expected in SHA.items():
        data = (SOURCE / name).read_bytes()
        actual = hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
        assert actual == expected, (name, actual, expected)
    from importlib.util import spec_from_file_location, module_from_spec
    def load(name):
        spec = spec_from_file_location(name, SOURCE / (name+".py"))
        mod = module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
        return mod
    load("team_migration")
    store = load("task_store")
    # No imports of engine/SDK/dispatcher code. Use the actual native enqueue, root,
    # migration, snapshot and wake methods and exact constants, not a reimplementation.
    tree = ast.parse((SOURCE/"tasks.py").read_text())
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name=="TasksFeature")
    methods = {"_root", "_legacy_path", "_ensure", "_snapshot", "_snapshot_locked", "enqueue", "wake"}
    cls.body = [n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name in methods]
    assert {n.name for n in cls.body} == methods
    consts = [n for n in tree.body if isinstance(n,ast.Assign) and any(
        isinstance(t, ast.Name) and t.id in {"CAPABILITIES","EXECUTION_MODES","FIXED_ACCEPTANCE"} for t in n.targets)]
    m = ast.Module(body=[ast.ImportFrom(module="__future__",names=[ast.alias(name="annotations")],level=0),*consts,cls],type_ignores=[])
    mod=types.ModuleType("tasks")
    import json,time
    mod.__dict__.update(Path=Path,threading=threading,json=json,time=time)
    exec(compile(ast.fix_missing_locations(m),str(SOURCE/"tasks.py"),"exec"),mod.__dict__)
    return store.TaskStore, mod

class G3(unittest.TestCase):
    setUp=baseline.Gate.setUp
    issue=baseline.Gate.issue
    call=baseline.Gate.call
    value=baseline.Gate.value

    def setup_native(self):
        self.stage=Path(self.tmp.name)/"g3"
        self.state=self.stage/"state"
        self.root=self.stage/"brains"/"civi-gate-fixture"
        self.state.mkdir(parents=True)
        self.root.mkdir(parents=True)
        (self.stage/".civi-gate-synthetic").write_text(g.STAGE_MARKER)
        self.ctx.state_dir=self.state
        self.ctx.data_dir=self.state/"plugin_data"
        self.ctx.data_dir.mkdir()
        with g.db(self.ctx) as c:
            self.a=g.create_space(c,"Synthetic workspace")
            self.b=g.create_space(c,"Other workspace")
        self.sid="a"*32
        p=patch.dict(sys.modules)
        p.start()
        self.addCleanup(p.stop)
        TaskStore, mod=load_core()
        self.feature=mod.TasksFeature()
        self.feature.store=TaskStore(self.state/"kanban.sqlite3")
        self.addCleanup(self.feature.store.close)
        def write(p,s):
            p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
        self.feature.deps=types.SimpleNamespace(brain_root=lambda x:x,atomic_write_text=write)
        self.feature._dispatcher_task=None
        self.feature._workers={}
        self.feature._snap_tlocks_guard=threading.Lock()
        self.feature._snap_tlocks={}
        self.feature._wake=asyncio.Event()
        mod.current=lambda:self.feature
        self.session={"id":self.sid,"brain":str(self.root),"channel":"web","archived":0}
        self.sessions=types.SimpleNamespace(db_path=self.state/"conversations.db",get_session=lambda sid:self.session if sid==self.sid else None)
        self.guards=[types.SimpleNamespace(slug="cbcc-an-toan",source="bundled",hooks={"pre_tool_call":[lambda **_:None]})]
        sys.modules.update(tasks=mod,gate_brain=types.SimpleNamespace(registered=lambda:[{"path":str(self.root)}]),
            sessions=types.SimpleNamespace(get_store=lambda:self.sessions),plugins_host=types.SimpleNamespace(_load_all=lambda _:{"plugins":self.guards}))
        env=patch.dict(os.environ,{"CBCC_CIVI_GATE_STAGE_ROOT":str(self.stage),"CBCC_CIVI_GATE_STAGE_SESSION":self.sid})
        env.start(); self.addCleanup(env.stop)
        deny_net=patch("socket.socket.connect",side_effect=AssertionError("network forbidden in G3"))
        deny_net.start(); self.addCleanup(deny_net.stop)

    def submit(self):
        _, token, _ = self.issue(permission="submit")
        tok=token["access_token"]
        r=self.value(tok,"civi_request_submit",{"title":"Draft synthetic","body":"Create a fictional draft summary","idempotency_key":"fixture-1"})
        return tok,r["id"]

    def admin(self,action,ident,**extra):
        return self.http.post(g.ROOT+"/admin",cookies={"javis_session":"owner-session"},headers={"Origin":baseline.BASE},
                              data={"action":action,"id":ident,**extra},follow_redirects=False)

    def jobs(self):
        return self.feature.store.list_tasks(str(self.root),include_archived=True)

    def test_native_queue_owner_approval_auto_and_no_result_leak(self):
        self.setup_native()
        tok, ident=self.submit()
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.assertEqual(self.jobs(),[])
        self.assertTrue(self.call(tok,"civi_request_dispatch",{"id":ident})["isError"])
        self.assertTrue(self.call(tok,"civi_request_submit",{"title":"x","body":"x","idempotency_key":"x","execution_mode":"full"})["isError"])
        self.assertEqual(self.admin("approve",ident).status_code,303)
        self.assertEqual(self.jobs(),[])
        self.assertEqual(self.admin("dispatch",ident).status_code,400)
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,303)
        job,=self.jobs()
        self.assertEqual(job["execution_mode"],"auto")
        self.assertEqual(job["capability"],"files")
        self.assertEqual(job["route"],"auto")
        self.assertEqual(job["chat_id"],"web:"+self.sid)
        self.assertEqual(job["metadata"]["acceptance_fixed"],g.DISPATCH_ACCEPTANCE)
        self.assertTrue(job["needs_approval"])
        self.assertEqual(job["status"],"triage")
        self.assertEqual(self.feature.store.board_mode(str(self.root)),"off")
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,303)
        self.assertEqual(len(self.jobs()),1)
        status=self.value(tok,"civi_request_status",{"id":ident})
        self.assertEqual(status,{"id":ident,"status":"queued","result":""})
        self.assertNotIn(job["id"],str(status))
        _, other, _=self.issue(permission="submit")
        self.assertTrue(self.call(other["access_token"],"civi_request_status",{"id":ident})["isError"])
        self.admin("release",ident,confirm="yes",result="premature")
        self.assertEqual(self.value(tok,"civi_request_status",{"id":ident})["result"],"")

    def test_fixture_worker_lifecycle_review_and_no_native_result_release(self):
        # Deliberately call only native storage lifecycle methods in the isolated
        # fixture. This is NOT a running TasksFeature dispatcher or real model.
        self.setup_native()
        tok, ident = self.submit()
        self.assertEqual(self.admin("approve",ident).status_code,303)
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,303)
        job, = self.jobs()
        store = self.feature.store
        tid=job["id"]
        self.assertEqual(store.board_mode(str(self.root)),"off")
        claim=store.claim(tid,"fixture-worker",engine_provider="fixture")
        self.assertEqual(claim["status"],"running")
        self.assertIsNone(store.claim(tid,"other-worker"))
        ready=store.prepared(tid,"fixture-worker",job["intent"],"files","auto",job["metadata"])
        self.assertEqual(ready["status"],"ready")
        self.assertEqual(ready["execution_mode"],"auto")
        run=store.claim(tid,"fixture-worker",engine_provider="fixture")
        self.assertEqual(run["status"],"running")
        # No external model, deterministic synthetic result.
        done=store.complete(tid,"fixture-worker","SYNTHETIC PRIVATE DRAFT",needs_approval=True)
        self.assertEqual(done["status"],"review")
        self.assertEqual(done["result"],"SYNTHETIC PRIVATE DRAFT")
        exposed=self.value(tok,"civi_request_status",{"id":ident})
        self.assertEqual(exposed,{"id":ident,"status":"queued","result":""})
        self.assertNotIn(tid,str(exposed))
        self.assertNotIn("SYNTHETIC PRIVATE DRAFT",str(exposed))
        self.assertEqual(store.board_mode(str(self.root)),"off")

    def test_cannot_dispatch_when_stage_disabled_or_unsafe(self):
        self.setup_native()
        _, ident=self.submit();self.admin("approve",ident)
        with patch.dict(os.environ,{"CBCC_CIVI_GATE_STAGE_ROOT":""}):
            self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.feature.store.set_orchestration(str(self.root),"auto")
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.feature.store.set_orchestration(str(self.root),"off")
        self.feature._dispatcher_task=object()
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.feature._dispatcher_task=None
        self.session["channel"]="telegram"
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.session["channel"]="web"; self.session["brain"]="wrong"
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.session["brain"]=str(self.root)
        self.guards[0].hooks={}
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.guards.clear()
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.assertEqual(self.jobs(),[])

    def test_revoke_after_approval(self):
        self.setup_native()
        tok, ident=self.submit();self.admin("approve",ident)
        with g.db(self.ctx) as c:
            gr=g.auth(c,tok,baseline.BASE)
            c.execute("UPDATE grants SET revoked=1 WHERE id=?",(gr["id"],))
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.assertEqual(self.jobs(),[])

    def test_crash_after_native_insert_is_uncertain_no_retry(self):
        self.setup_native()
        tok, ident=self.submit();self.admin("approve",ident)
        orig=self.feature.enqueue
        def broken(*a,**kw):
            orig(*a,**kw)
            raise RuntimeError("simulated lost acknowledgement")
        with patch.object(self.feature,"enqueue",side_effect=broken):
            self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,303)
        self.assertEqual(self.value(tok,"civi_request_status",{"id":ident})["status"],"dispatch_uncertain")
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,400)
        self.assertEqual(len(self.jobs()),1)

    def test_native_idempotency_after_gate_transaction_rollback(self):
        self.setup_native()
        tok, ident=self.submit();self.admin("approve",ident)
        with self.assertRaises(RuntimeError):
            with g.db(self.ctx) as c:
                g.dispatch(c,self.ctx,ident,{"confirm":"yes"})
                raise RuntimeError("crash before gate commit")
        self.assertEqual(self.value(tok,"civi_request_status",{"id":ident})["status"],"approved")
        self.assertEqual(len(self.jobs()),1)
        self.assertEqual(self.admin("dispatch",ident,confirm="yes").status_code,303)
        self.assertEqual(len(self.jobs()),1)
        self.assertEqual(self.value(tok,"civi_request_status",{"id":ident})["status"],"queued")

    def test_migration_preserves_old_rows(self):
        # Start from a simulated 0.1 schema with real 0.1 data already present.
        tok,ident=self.submit()
        with sqlite3.connect(g.path_for(self.ctx)) as c:
            c.execute("ALTER TABLE requests DROP COLUMN native_task_id")
        self.assertEqual(self.value(tok,"civi_request_status",{"id":ident})["status"],"pending")
        with g.db(self.ctx) as c:
            self.assertEqual(g.row(c,"SELECT native_task_id FROM requests WHERE id=?",(ident,))["native_task_id"],"")

if __name__=="__main__":
    unittest.main()
