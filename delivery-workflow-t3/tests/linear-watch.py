"""Black-box Linear gate tests with disposable briefs and a fake CLI."""
import datetime
import json
from pathlib import Path
import subprocess
import tempfile
import time

bin_dir = Path(__file__).resolve().parents[1] / "bin"
body = """# Current brief
Delivery: pilot
Role: @planner | g1 | p1 | active
Release: /plugin/SKILL.md @1.14.0
Model: verified
Workspace: main
Now: pilot
Authority: observe
Gates: none
Jobs: none
Evidence: tests
Next: check
CTX: continue
Progress: active
"""


def run(*args, rc=0):
    result = subprocess.run([bin_dir / "pl-linear-watch", folder, *args], capture_output=True)
    assert result.returncode == rc, (args, result.stderr, result.returncode)
    if result.stdout:
        return json.loads(result.stdout)


def brief(path, text):
    subprocess.run([bin_dir / "pl-brief", "update", path, "--expect", "new"],
                   input=text.encode(), check=True, stdout=subprocess.DEVNULL)


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    folder = root / "state"
    cli = root / "linear"
    cli.write_text("""#!/usr/bin/env python3
import json, sys
query = sys.stdin.read()
assert 'mutation' not in query and 'body' not in query
cursor = json.loads(sys.argv[-1])['c0']
print(open('second' if cursor else 'first').read())
""")
    cli.chmod(0o700)
    brief(root / "old", body)
    brief(root / "new", body.replace("g1 | p1", "g2 | p2"))
    run("init", "p1", root / "old", "pilot", root, cli, "DEMO-1")
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    key = "DEMO-1/comments/a@" + stamp
    run("own", "p1", "write-1", key)
    row = dict(id="a", createdAt=stamp, editedAt=None, parent=None)
    change = dict(id="h", createdAt=stamp, fromState={"name": "Done"}, toState={"name": "Open"})

    def page(kind, rows, more=False):
        return {"identifier": "DEMO-1", kind: {"nodes": rows,
                "pageInfo": {"hasNextPage": more, "endCursor": "next" if more else None}}}

    def first(history, more=False):
        (root / "first").write_text(json.dumps({"data": {
            "i0": page("comments", [row], more), "i1": page("history", history)}}))

    first([])
    run("gate", "p1", rc=1)
    assert run("health")["pending"] == 0
    run("mode", "p1", "notify", "--verified", rc=2)
    # Oldest-first history with a reopen only on page two.
    old = dict(change, createdAt="2020-01-01T00:00:00Z")
    (root / "first").write_text(json.dumps({"data": {
        "i0": page("comments", [row]), "i1": page("history", [old] * 25, True)}}))
    (root / "second").write_text(json.dumps({"data": {"i0": page("history", [change])}}))
    run("gate", "p1", rc=1)
    observed = run("inbox", "p1")
    assert list(observed) == ["DEMO-1/history/h@" + stamp]
    run("mode", "p1", "notify", "--verified", rc=2)
    run("ack", "p1", "checkpoint", *observed)
    run("mode", "p1", "notify", rc=2)
    run("mode", "p1", "notify", "--verified")
    run("gate", "p1", rc=1)
    first([change, dict(change, id="h2")], True)
    (root / "second").write_text(json.dumps({"data": {
        "i0": page("comments", [dict(row, id="b", parent={"id": "a"})])}}))
    assert run("health")["requests"] == 0
    for expected in [0, 0, 0, 1]:
        journal = folder / "watch.json"
        state = json.loads(journal.read_text())
        state["lease"] = 0
        journal.write_text(json.dumps(state))
        run("gate", "p1", rc=expected)
    assert run("health")["exhausted"] == 2
    run("gate", "p1", rc=1)
    inbox = run("inbox", "p1")
    assert len(inbox) == 2 and {e["kind"] for e in inbox.values()} == {"comment", "state"}
    assert all("delivered" in e for e in inbox.values())
    run("rebind", "p2", root / "new", rc=2)
    run("pause")
    run("gate", "p1", rc=1)
    run("rebind", "p2", root / "new")
    run("gate", "p1", rc=2)
    assert run("inbox", "p2") == inbox
    run("ack", "p2", "handled", *inbox)
    run("ack", "p2", "handled", *inbox)
    row["editedAt"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    first([change], True)
    run("gate", "p2", rc=1)
    assert [v["kind"] for v in run("inbox", "p2").values()] == ["edit"]
    prior = run("health")
    (root / "second").write_text('{"errors":[{}]}')
    run("gate", "p2", rc=1)
    failed = run("health")
    assert failed["success"] == prior["success"] and failed["failures"] == 1
    assert failed["retry"] > time.time() and failed["pending"] == 1
    assert not (folder / "watch.json").stat().st_mode & 0o077

    assert failed["failed_attempts"] == 1 and failed["last_failure"]["stage"] == "linear_read"
    run("gate", "p2", rc=1)  # backoff is not another failure
    assert run("health")["failed_attempts"] == 1
    run("ack", "p2", "edit", *run("inbox", "p2"))
    first([change])

    def age(seconds):
        state = json.loads(journal.read_text())
        state.update(success=time.time() - seconds, retry=0)
        journal.write_text(json.dumps(state))
        return state["success"]

    boundary = age(2600)
    assert run("health")["stale"]
    run("gate", "p2", rc=1)
    gap = run("health")
    assert gap["failures"] == 0 and gap["failed_attempts"] == 1
    assert gap["needs_reconciliation"] and gap["reconcile_from"] == boundary
    age(400)
    run("reconcile", "p2", "1", "too-early", rc=2)
    run("gate", "p2", rc=1)
    run("gate", "p2", rc=1)
    gap = run("health")
    assert gap["gap_count"] == 2 and gap["max_gap_seconds"] >= 2600
    assert gap["last_gap_seconds"] < 300 and gap["reconcile_from"] == boundary
    run("mode", "p2", "notify", "--verified", rc=2)
    run("reconcile", "p2", "1", "old", rc=2)
    run("reconcile", "p2", "2", "verified")
    assert not run("health")["needs_reconciliation"]
    assert run("health")["last_reconciliation"]["start"] == boundary
    run("mode", "p2", "notify", "--verified")
    row["id"] = "late"
    first([change])
    run("gate", "p2")
    run("own", "p2", "late-write", "DEMO-1/comments/late@" + row["editedAt"])
    assert run("health")["late_own_events"] == 1 and run("health")["lease"] == 0
    row["editedAt"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    first([change])
    run("gate", "p2")
    assert len(run("inbox", "p2")) == 1

    # Upgrade the existing journal without dropping its receipts.
    import sqlite3
    import shlex
    claim = root / "planner-pilot-g2"
    claim.write_text("p2\n")
    db = root / "scheduler.sqlite"
    con = sqlite3.connect(db)
    con.execute("CREATE TABLE scheduled_tasks(task_id,project_id,thread_id,enabled,thread_mode,"
                "send_mode,gate_script,schedule_json,next_run_at)")
    command = shlex.join([str(bin_dir / "pl-linear-watch"), str(folder.resolve()), "timer"])
    def schedule(thread="p2", gate=command, elapsed=1):
        con.execute("DELETE FROM scheduled_tasks")
        due = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(seconds=elapsed)
        con.execute("INSERT INTO scheduled_tasks VALUES('task','project',?,1,'continue','queue',?,?,?)",
                    (thread, gate, '{"type":"interval","everyMs":120000}', due.isoformat()))
        con.commit()

    run("mode", "p2", "observe")
    run("ack", "p2", "prior", *run("inbox", "p2"))
    run("bind", "p2", db, "task", "project", claim)
    schedule(gate="old gate p1")
    assert run("health")["binding_error"] == "saved gate mismatch"
    run("gate", "p1", rc=2)
    assert run("health")["last_rejected_gate"]["error"] == "wrong destination"
    schedule("p1")
    run("timer", rc=1)
    assert run("health")["last_failure"]["error"] == "schedule destination mismatch"
    schedule()
    claim.write_text("retired")
    assert run("health")["binding_error"] == "claim mismatch"
    claim.write_text("p2")
    newer = root / "planner-pilot-g3"
    newer.write_text("p3")
    assert run("health")["binding_error"] == "newer planner claim"
    newer.unlink()
    age(1)
    run("gate", "p2", rc=1)
    run("gate", "p2", rc=1)
    assert run("health")["manual_scans"] == 2 and run("health")["timer_scans"] == 0
    run("mode", "p2", "notify", "--verified", rc=2)
    schedule(elapsed=-120)
    run("timer", rc=1)
    assert run("health")["timer_scans"] == 0
    age(1)
    for i in range(2):
        schedule()
        run("timer", rc=1)
    assert run("health")["timer_scans"] == 2
    run("mode", "p2", "notify", "--verified")
    row["id"] = "incoming"
    first([])
    run("gate", "p2", rc=1)
    schedule()
    run("timer")
    assert run("health")["pending"] == 1
    run("pause")
    run("rebind", "p1", root / "old", rc=2)
    claim = root / "planner-pilot-g3"
    claim.write_text("p3")
    brief(root / "third", body.replace("g1 | p1", "g3 | p3"))
    run("rebind", "p3", root / "third", "--claim", claim)
    assert run("health")["binding_error"] == "schedule destination mismatch"
    schedule("p3")
    run("timer", rc=1)
    assert run("health")["timer_scans"] == 1 and run("health")["pending"] == 1
    run("ack", "p3", "verified", *run("inbox", "p3"))
    schedule("p3")
    run("timer", rc=1)
    run("mode", "p3", "notify", "--verified")
    # Quiet recovery never wakes. An eligible event still wakes across a gap.
    age(360)
    schedule("p3")
    run("timer", rc=1)
    assert run("health")["needs_reconciliation"]
    row["id"] = "queued"
    first([])
    schedule("p3")
    run("timer")
    age(360)
    schedule("p3")
    run("timer", rc=1)  # existing lease
    assert len(run("inbox", "p3")) == 1
    run("ack", "p3", "checkpoint", *run("inbox", "p3"))
    current = run("health")
    assert current["needs_reconciliation"]
    run("reconcile", "p3", str(current["gap_count"]), "independent-read")
    assert not run("health")["needs_reconciliation"]
    con.close()
