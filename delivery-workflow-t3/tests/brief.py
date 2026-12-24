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
Route: @orchestrator/sample | g7 | sample-id | active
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
Event: example/sample/g7/done/R1/v1
"""


def run(*args, data="", ok=True):
    result = subprocess.run([tool, *args], input=data.encode(), capture_output=True)
    assert (result.returncode == 0) == ok, (args, result.stderr)
    return result.stdout


with tempfile.TemporaryDirectory() as tmp:
    target = Path(tmp) / "current.md"
    run("update", target, "--expect", "new", data=body)
    old = target.read_bytes()
    pin = body.replace("@1.13.0", "@1.15.0")
    run("check", target, "--parallelism", "proactive", ok=False)
    tagged = pin.replace("/plugin/", "/plugin@0.0.1/")
    run("update", target, "--expect", sha256(old).hexdigest(), data=tagged, ok=False)
    assert target.read_bytes() == old
    for row in ("", "auto | A | none | full | done", "proactive | A | UI | full | done",
                "maximum | A | UI | blocked: | done", "proactive | A | UI | clear: UI | none",
                "pending | A | UI | sequence | done", "sequential | A | none | full | done",
                "maximum | none | none | full | done", "proactive | A | UI | idle | done",
                "pending | A | UI | pending | answer\nParallelism: pending | A | UI | pending | answer"):
        run("update", target, "--expect", sha256(old).hexdigest(),
            data=pin + ("Parallelism: " + row if row else ""), ok=False)
        assert target.read_bytes() == old
    for row in ("pending | A | UI | pending | answer", "sequential | A | UI | sequence | done",
                "maximum | A | none | full | done", "proactive | A | UI | blocked: Mac | release",
                "proactive | none | UI | clear: UI | closure"):
        run("update", target, "--expect", sha256(target.read_bytes()).hexdigest(),
            data=pin + "Parallelism: " + row)
        run("check", target, "--parallelism", row.split()[0])
        run("recover", target, sha256(old).hexdigest())
    run("check", target, "--parallelism", "maximum", ok=False)


with tempfile.TemporaryDirectory() as tmp:
    for adjacent in (False, True):
        base = Path(tmp) / str(adjacent)
        base.mkdir()
        target = base / "current.md"
        source = base / "old.md" if adjacent else target
        source.write_bytes(b"legacy\xff")
        sha = json.loads(run("health", source))["sha256"]
        folder = base / "current.md.history"
        folder.mkdir()
        obj = folder / (sha + ".md")
        obj.write_bytes(source.read_bytes())  # interrupted after archiving
        extra = ["--source", source] if adjacent else []
        run("update", target, "--expect", sha, *extra, data=body)
        assert run("recover", target, "original") == b"legacy\xff"
        backup = folder / "previous"
        assert backup.read_bytes() == target.read_bytes()
        backup.unlink()  # simulate 1.13.0 first import
        for revision in range(3):
            saved = target.read_bytes()
            for damaged in (None, b"", b"# Sample brief (hand written)"):
                if damaged is None:
                    target.unlink()
                else:
                    target.write_bytes(damaged)
                expected = "new" if damaged is None else sha256(damaged).hexdigest()
                run("update", target, "--expect", expected, data=body, ok=False)
                assert (target.read_bytes() if target.exists() else None) == damaged
                target.write_bytes(saved)
            run("update", target, "--expect", sha256(saved).hexdigest(), data=body + str(revision))
            assert run("recover", target, "original") == obj.read_bytes()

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
    lane = body.replace("@owner | g2 | owner-id", "@orchestrator/sample | g7 | sample-id")
    lane = lane.replace("Route: @orchestrator/sample | g7 | sample-id | active\n", "")
    run("update", child, "--expect", "new", data=lane)
    assert run("resolve", path, "example", "@orchestrator/sample", child) == b"sample-id\n"
    run("resolve", path, "another", "@orchestrator/sample", child, ok=False)
    run("resolve", path, "example", "@planner", child, ok=False)
    key = "example/sample/g7/done/R1/v1"
    for kind, subject, expected in (("action", key, b"repeat"), ("action", key+"b", b"process"),
                                    ("urgent", key, b"inspect"), ("routine", key, b"quiet"),
                                    ("uncertain", key, b"reconcile")):
        assert run("event", path, kind, subject).strip() == expected
    for change in ("g8 | sample-id | active", "g7 | sample-id | retired"):
        run("update", path, "--expect", sha256(path.read_bytes()).hexdigest(),
            data=body.replace("g7 | sample-id | active", change))
        run("resolve", path, "example", "@orchestrator/sample", child, ok=False)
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
    run("resolve", adjacent, "example", "@orchestrator/sample", child, ok=False)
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


with tempfile.TemporaryDirectory() as tmp:
    summary = "Parallelism: proactive | tests | UI, API | blocked: missing revision | publication"
    search = "Search: M2 | design outside tests"
    ui = "Ready: design | UI | sent | message12 | reply"
    api = "Ready: API fit | API | blocked | needs v2 | publication"

    def assess(*rows, ok=False, status=summary):
        path = Path(tmp) / sha256(str((rows, status)).encode()).hexdigest()
        draft = body.replace("@1.13.0", "@1.16.0") + "\n".join((status, *rows))
        run("update", path, "--expect", "new", data=draft)
        run("check", path)
        run("check", path, "--parallelism", status.split()[1], ok=ok)

    assess(search, ui, api, ok=True)
    assess(search, ui, api, ok=True, status=summary.replace("proactive", "maximum"))
    assess(ui, api)
    assess(search, search, ui, api)
    assess(search)
    assess(search, ui)
    assess(search, ui, ui, api)
    for invalid in ("ready", "started", "scheduled", ""):
        assess(search, ui.replace("sent", invalid), api)
    assess(search, ui, api.replace("needs v2", ""))
    assess(search, ui, api.replace("publication", "unknown"))
    full = "Parallelism: proactive | tests | none | full | completion"
    assess(status=full)
    assess(search, ui.replace("sent", "started"), ok=True, status=full)
    assess(search, "Ready: M2 | all | clear | no disjoint changes | completion", ok=True, status=full)
    assess(status="Parallelism: sequential | tests | UI | sequence | completion", ok=True)
    assess(status="Parallelism: pending | tests | UI | pending | answer", ok=True)

# H35: a continuing lane can reach the new independent overseer only after
# updating its route. No T3 parent field is needed for either direction.
with tempfile.TemporaryDirectory() as tmp:
    owner, lane = Path(tmp) / "owner.md", Path(tmp) / "lane.md"
    current = body.replace("@1.13.0", "@1.17.0") + "Parallelism: pending | review | none | pending | answer\n"
    old = current.replace("Role: @owner", "Route: @owner").replace(
        "Route: @orchestrator", "Role: @orchestrator")
    new = current.replace("g2 | owner-id", "g3 | root-id")
    run("update", owner, "--expect", "new", data=current)
    run("update", lane, "--expect", "new", data=old)
    assert run("resolve", lane, "example", "@owner", owner) == b"owner-id\n"
    prior = sha256(owner.read_bytes()).hexdigest()
    run("update", owner, "--expect", prior, data=new)
    run("resolve", lane, "example", "@owner", owner, ok=False)
    run("update", lane, "--expect", sha256(lane.read_bytes()).hexdigest(),
        data=old.replace("g2 | owner-id", "g3 | root-id"))
    assert run("resolve", lane, "example", "@owner", owner) == b"root-id\n"
    assert run("resolve", owner, "example", "@orchestrator/sample", lane) == b"sample-id\n"
    assert sha256(run("recover", owner, prior)).hexdigest() == prior
