"""Exercise the installed CLI with disposable delivery state."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile

tool = Path(__file__).resolve().parents[1] / "bin/pl-brief"
body = """# Current brief
Delivery: example
Role: @owner | g2 | owner-id | active
Route: @orchestrator/ops | g7 | ops-id | active
Release: /plugin/skills/t3-delivery-owner/SKILL.md @1.13.0
Model: Astra high
Workspace: main at abc
Now: phase one
Authority: gated
Gates: approval pending
Jobs: review R1
Evidence: tests passed
Next: wait for R1
CTX: compact=3
Progress: 2026-12-14 review started
Event: example/ops/g7/done/R1/v1
"""


def run(*args, data="", ok=True):
    result = subprocess.run([tool, *args], input=data.encode(), capture_output=True)
    assert (result.returncode == 0) == ok, (args, result.stderr)
    return result.stdout


with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "old file.md"
    legacy = b"# Current status\r\n" + b"Evidence\r\n" * 10000
    path.write_bytes(legacy)
    start = sha256(legacy).hexdigest()
    for bad in (body.replace("\n", "\r\n"), body * 2, body.replace("Jobs:", "Other:"), body + "å" * 10000,
                body + "\n" * 160 + "text", body + "Route: @owner | g2 | two | active"):
        run("update", path, "--expect", start, data=bad, ok=False)
        assert path.read_bytes() == legacy
    run("update", path, "--expect", start, data=body)
    first = path.read_bytes()
    assert run("recover", path, "original") == legacy
    run("update", path, "--expect", start, data=body)
    assert path.read_bytes() == first
    run("update", path, "--expect", start, data=body + "changed", ok=False)
    assert path.read_bytes() == first
    child = path.parent / "other.md"
    lane = body.replace("@owner | g2 | owner-id", "@orchestrator/ops | g7 | ops-id")
    lane = lane.replace("Route: @orchestrator/ops | g7 | ops-id | active\n", "")
    run("update", child, "--expect", "new", data=lane)
    assert run("resolve", path, "example", "@orchestrator/ops", child) == b"ops-id\n"
    run("resolve", path, "another", "@orchestrator/ops", child, ok=False)
    run("resolve", path, "example", "@planner", child, ok=False)
    key = "example/ops/g7/done/R1/v1"
    for kind, subject, expected in (("action", key, b"repeat"), ("action", key+"b", b"process"),
                                    ("urgent", key, b"inspect"), ("routine", key, b"quiet"),
                                    ("uncertain", key, b"reconcile")):
        assert run("event", path, kind, subject).strip() == expected
    for change in ("g8 | ops-id | active", "g7 | ops-id | retired"):
        run("update", path, "--expect", sha256(path.read_bytes()).hexdigest(),
            data=body.replace("g7 | ops-id | active", change))
        run("resolve", path, "example", "@orchestrator/ops", child, ok=False)
    assert run("recover", path, "original") == legacy
    assert run("recover", path, sha256(first).hexdigest()) == first
    assert run("read", path) == path.read_bytes()
    run("update", path, "--expect", sha256(path.read_bytes()).hexdigest(),
        data=body + "Exception: live approvals through R1\n" + "x" * 20000)
    assert json.loads(run("health", path))["status"] == "exception"
    adjacent = path.parent / "side.md"
    source = path.parent / "pinned.md"
    source.write_bytes(legacy)
    run("update", adjacent, "--source", source, "--expect", start, data=body)
    assert source.read_bytes() == run("recover", adjacent, "original") == legacy
    before = sha256(child.read_bytes()).hexdigest()
    jobs = [subprocess.Popen([tool, "update", child, "--expect", before],
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE) for _ in range(2)]
    for i, job in enumerate(jobs):
        job.stdin.write((lane + str(i)).encode())
        job.stdin.close()
    assert sorted(job.wait() for job in jobs) == [0, 1]
    run("update", adjacent, "--expect", sha256(first).hexdigest(),
        data=body.replace("owner-id | active", "owner-id | retired"))
    run("resolve", adjacent, "example", "@orchestrator/ops", child, ok=False)
    assert (path.parent / "side.md.history/previous").read_bytes() == first
    run("update", adjacent, "--expect", sha256(adjacent.read_bytes()).hexdigest(),
        data=body.replace("example", "other"), ok=False)
    path.write_bytes(path.read_bytes().replace(b"R1", b"R2"))
    run("check", path, ok=False)
    original = next((path.parent / "side.md.history").glob("*.md"))
    original.chmod(0o600)
    original.write_bytes(b"corrupt")
    run("check", adjacent, ok=False)
    assert json.loads(run("health", adjacent))["status"] == "legacy or invalid"
    run("update", adjacent, "--expect", sha256(adjacent.read_bytes()).hexdigest(), data=body + "more", ok=False)
