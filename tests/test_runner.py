"""Tests for AgentRunner and prompt discovery."""

from __future__ import annotations

from pathlib import Path

import pytest

from simplecode.errors import AgentError, PipelineConfigError
from simplecode.runner import AgentRunner, discover_prompts
from simplecode.runtime import RUNTIMES


def test_discover_prompts_sorted(tmp_path: Path) -> None:
    (tmp_path / "3.md").write_text("third")
    (tmp_path / "1.md").write_text("first")
    (tmp_path / "2.md").write_text("second")

    prompts = discover_prompts(tmp_path)

    assert [p.name for p in prompts] == ["1.md", "2.md", "3.md"]


def test_discover_prompts_ignores_non_numbered(tmp_path: Path) -> None:
    (tmp_path / "1.md").write_text("one")
    (tmp_path / "2.md").write_text("two")
    (tmp_path / "README.md").write_text("ignore me")
    (tmp_path / "notes.txt").write_text("ignore me too")

    prompts = discover_prompts(tmp_path)

    assert [p.name for p in prompts] == ["1.md", "2.md"]


def test_discover_prompts_missing_dir(tmp_path: Path) -> None:
    with pytest.raises(PipelineConfigError, match="not found"):
        discover_prompts(tmp_path / "nonexistent")


def test_discover_prompts_empty_dir(tmp_path: Path) -> None:
    with pytest.raises(PipelineConfigError, match="No numbered prompts"):
        discover_prompts(tmp_path)


def test_discover_prompts_gap_in_numbering(tmp_path: Path) -> None:
    (tmp_path / "1.md").write_text("one")
    (tmp_path / "3.md").write_text("three")

    with pytest.raises(PipelineConfigError, match="Gap in prompt numbering"):
        discover_prompts(tmp_path)


def test_cursor_creates_chat_and_resumes_every_prompt(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    prompts = tmp_path / "prompts"
    prompts.mkdir()
    (prompts / "1.md").write_text("first")
    (prompts / "2.md").write_text("second")
    chat_id = "174c67c9-b383-4db1-8ab8-2a737f589789"
    calls: list[tuple[list[str], str]] = []

    def fake_exec(cmd: list[str], prompt: str, *_args: object, **_kwargs: object) -> str:
        calls.append((cmd, prompt))
        return chat_id if cmd == ["agent", "create-chat"] else "ok"

    monkeypatch.setattr("simplecode.runner.exec_cli", fake_exec)
    runner = AgentRunner(
        "planner", RUNTIMES["cursor"], tmp_path / "output", 30, "pipeline-session"
    )

    runner.run(prompts, working_dir=tmp_path)

    assert calls[0] == (["agent", "create-chat"], "")
    assert len(calls) == 3
    for cmd, _prompt in calls[1:]:
        assert cmd[-2:] == ["--resume", chat_id]
    assert (
        tmp_path / "output" / "planner" / ".cursor-session-id"
    ).read_text().strip() == chat_id


def test_cursor_reuses_persisted_chat_after_runner_reconstruction(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    prompts = tmp_path / "prompts"
    prompts.mkdir()
    (prompts / "1.md").write_text("first")
    chat_id = "174c67c9-b383-4db1-8ab8-2a737f589789"
    session_dir = tmp_path / "output" / "planner"
    session_dir.mkdir(parents=True)
    (session_dir / ".cursor-session-id").write_text(f"{chat_id}\n")
    calls: list[list[str]] = []

    def fake_exec(cmd: list[str], *_args: object, **_kwargs: object) -> str:
        calls.append(cmd)
        return "ok"

    monkeypatch.setattr("simplecode.runner.exec_cli", fake_exec)
    runner = AgentRunner(
        "planner", RUNTIMES["cursor"], tmp_path / "output", 30, "pipeline-session"
    )

    runner.run(prompts, working_dir=tmp_path)

    assert len(calls) == 1
    assert calls[0][-2:] == ["--resume", chat_id]


def test_cursor_rejects_invalid_created_chat_id(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    prompts = tmp_path / "prompts"
    prompts.mkdir()
    (prompts / "1.md").write_text("first")
    monkeypatch.setattr("simplecode.runner.exec_cli", lambda *_args, **_kwargs: "not-a-uuid")
    runner = AgentRunner(
        "planner", RUNTIMES["cursor"], tmp_path / "output", 30, "pipeline-session"
    )

    with pytest.raises(AgentError, match="invalid chat ID"):
        runner.run(prompts, working_dir=tmp_path)
