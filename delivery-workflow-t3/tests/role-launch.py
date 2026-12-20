"""Check the launch contract at the role entry points agents actually read."""
from pathlib import Path

skills = Path(__file__).resolve().parents[1] / "skills"
for name in ("implementation-orchestrator", "delivery-owner"):
    entry = (skills / ("t3-" + name) / "SKILL.md").read_text()
    assert any("top-level" in p and "HANDOFF_DUE" in p and "t3_thread_send" in p
               for p in entry.split("\n\n")), name
    assert "message-started turn's own notice" not in entry

startup = (skills / "t3-roadmap-planner/references/workflow-startup.md").read_text()
prompt = startup.split("## Child startup prompt", 1)[1]
assert "pass it as `message`" in prompt and "pass it as `task`" not in prompt
assert prompt.count("overseer:") == 1 and "Startup verifier:" in prompt
assert "workspaceStrategy.type" in prompt and "existing_worktree" in prompt
assert "Wait for one CONTINUE" in prompt and "If a human gate is pending" in prompt

managed = (skills / "t3-implementation-orchestrator/references/managed-execution.md").read_text()
intro = managed.split("## Startup and acknowledgement", 1)[1].split("## ", 1)[0]
assert "send the startup ACK" in intro and "startup verifier" in intro
assert "t3_thread_send" in intro and "top-level" in intro
assert "receives your completion notices" not in " ".join(managed.split())
handoff = managed.split("When transfer is due", 1)[1].split("## ", 1)[0]
assert all(term in handoff for term in ("HANDOFF_DUE", "t3_thread_send", "current owner"))
assert "notes reach" not in handoff
