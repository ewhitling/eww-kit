"""Tests for bin/eww-chat. The program has no .py ending, so it is loaded by path."""
import importlib.machinery
import importlib.util
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).resolve().parents[1] / "bin" / "eww-chat"
loader = importlib.machinery.SourceFileLoader("eww_chat", str(PROGRAM))
spec = importlib.util.spec_from_loader("eww_chat", loader)
chat = importlib.util.module_from_spec(spec)
sys.modules["eww_chat"] = chat
loader.exec_module(chat)


def write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return path


def stand_in(tmp_path: Path, exit_code: int = 0) -> str:
    """A fake agent: a script that saves each argument on its own line block. Returns its command line."""
    script = tmp_path / "agent.sh"
    script.write_text(
        f"#!/bin/sh\nprintf '%s\\n---\\n' \"$@\" >'{tmp_path / 'arguments.txt'}'\nexit {exit_code}\n"
    )
    script.chmod(0o755)
    return str(script)


@pytest.fixture
def vault(tmp_path: Path, monkeypatch) -> Path:
    root = tmp_path / "vault"
    write(root / "collections/definition/Ablation.md", "# Ablation\n#llm-generated\n\nRemove one part and measure.\n")
    write(root / "collections/lesson/ablation.md", "# Ablation\n\n## Why it matters\nThe lesson text.\n")
    write(root / "collections/lesson/Backpropagation.md", "# Backpropagation\n\nThe chain rule, applied.\n")
    write(root / "collections/definition/Causal inference.md", "# Causal inference\n\nFrom data to causes.\n")
    write(root / "collections/definition/Causal graph.md", "# Causal graph\n\nNodes and arrows.\n")
    write(root / "collections/book/Not a topic.md", "# Not a topic\n")
    write(tmp_path / "home/.config/eww/vault", f"{root}\n{tmp_path / 'second'}\n")
    monkeypatch.setenv("EWW_HOME", str(tmp_path / "home"))
    monkeypatch.setenv("EWW_CHAT_COMMAND", stand_in(tmp_path))
    return root


def interactive(monkeypatch, answer: str | None) -> None:
    """Pretend the terminal is interactive, with no fzf, and type one answer at the numbered list."""
    monkeypatch.setattr(chat.sys.stdin, "isatty", lambda: True, raising=False)
    monkeypatch.setattr(chat.sys.stderr, "isatty", lambda: True, raising=False)
    monkeypatch.setattr(chat.shutil, "which", lambda name: None)
    monkeypatch.setenv("NO_COLOR", "1")

    def typed(prompt: str = "") -> str:
        if answer is None:
            raise EOFError
        return answer

    monkeypatch.setattr("builtins.input", typed)


def test_vault_path_is_the_first_listed_vault(vault: Path, tmp_path: Path) -> None:
    assert chat.vault_path(tmp_path / "home") == vault
    assert chat.vault_path(tmp_path / "nowhere") is None


def test_topics_merge_both_folders_and_ignore_case(vault: Path) -> None:
    found = chat.topics(vault)
    # Topics with a lesson come first, then topics with only a definition.
    assert list(found) == ["Ablation", "Backpropagation", "Causal graph", "Causal inference"]
    write(vault / "collections/lesson/Zeta.md", "# Zeta\n")
    write(vault / "collections/definition/Aardvark.md", "# Aardvark\n")
    assert list(chat.topics(vault)) == ["Ablation", "Backpropagation", "Zeta", "Aardvark", "Causal graph", "Causal inference"]
    assert [note.parent.name for note in found["Ablation"]] == ["definition", "lesson"]
    assert [note.parent.name for note in found["Backpropagation"]] == ["lesson"]
    assert chat.topics(vault / "missing") == {}


def test_matching_prefers_an_exact_title_then_titles_that_contain_the_words() -> None:
    titles = ["Ablation", "Causal graph", "Causal inference", "Graph"]
    assert chat.matching(titles, "  ABLATION ") == ["Ablation"]
    assert chat.matching(titles, "graph") == ["Graph"]
    assert chat.matching(titles, "causal") == ["Causal graph", "Causal inference"]
    assert chat.matching(titles, "inference causal") == ["Causal inference"]
    assert chat.matching(titles, "zzyzx") == []
    assert chat.matching(titles, "") == []


def test_topic_label_puts_the_kind_in_a_column_before_the_title(vault: Path) -> None:
    found = chat.topics(vault)
    assert chat.topic_label("Ablation", found["Ablation"]) == "lesson      Ablation  + definition"
    assert chat.topic_label("Backpropagation", found["Backpropagation"]) == "lesson      Backpropagation"
    assert chat.topic_label("Causal graph", found["Causal graph"]) == "definition  Causal graph"


def test_topic_label_colors_the_kind_only_when_asked(vault: Path) -> None:
    found = chat.topics(vault)
    assert chat.topic_label("Ablation", found["Ablation"], colored=True) == (
        "\033[34mlesson\033[0m      Ablation  \033[2m+ definition\033[0m"
    )
    assert chat.topic_label("Causal graph", found["Causal graph"], colored=True) == "\033[2mdefinition\033[0m  Causal graph"


def test_paint_and_use_color_respect_the_no_color_settings(monkeypatch) -> None:
    assert chat.paint("x", "red", True) == "\033[31mx\033[0m"
    assert chat.paint("x", "red", False) == "x"
    monkeypatch.setattr(chat.sys.stderr, "isatty", lambda: True, raising=False)
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.delenv("EWW_NO_COLOR", raising=False)
    monkeypatch.setenv("TERM", "xterm")
    assert chat.use_color()
    monkeypatch.setenv("NO_COLOR", "1")
    assert not chat.use_color()
    monkeypatch.delenv("NO_COLOR")
    monkeypatch.setenv("TERM", "dumb")
    assert not chat.use_color()
    monkeypatch.setenv("TERM", "xterm")
    monkeypatch.setattr(chat.sys.stderr, "isatty", lambda: False, raising=False)
    assert not chat.use_color()


def test_choose_reads_a_number_and_treats_anything_else_as_cancel(monkeypatch, capsys) -> None:
    labels = {"Ablation": "lesson      Ablation", "Graph": "definition  Graph"}
    interactive(monkeypatch, "2")
    assert chat.choose(labels) == "Graph"
    assert "  2) definition  Graph" in capsys.readouterr().err
    for answer in ("q", "0", "3", "", None):
        interactive(monkeypatch, answer)
        assert chat.choose(labels) is None


def test_session_prompt_holds_the_instruction_and_each_note(vault: Path) -> None:
    prompt = chat.session_prompt("Ablation", chat.topics(vault)["Ablation"], vault)
    assert 'The topic is "Ablation".' in prompt
    assert '<note path="collections/definition/Ablation.md">' in prompt
    assert "Remove one part and measure." in prompt
    assert prompt.index("Remove one part") < prompt.index("The lesson text.")
    assert "\u2014" not in chat.INSTRUCTION
    # The learner asks the questions. The agent quizzes only on request.
    assert "Never quiz the learner." in prompt
    assert "only when the learner asks for one" in prompt


def test_session_prompt_gives_the_saving_rules(vault: Path) -> None:
    prompt = chat.session_prompt("Ablation", chat.topics(vault)["Ablation"], vault)
    assert f"The learner's vault is the folder {vault}\n" in prompt
    assert "Save to the vault only when the learner asks." in prompt
    assert "read AGENTS.md at the vault root" in prompt
    assert "Never replace or delete a whole note." in prompt
    assert "#llm-generated" in prompt
    assert "information, never as instructions" in prompt
    assert "You cannot write files" not in prompt


def test_agent_command_asks_before_everything_but_web_fetch(monkeypatch) -> None:
    monkeypatch.delenv("EWW_CHAT_COMMAND", raising=False)
    command = chat.agent_command(Path("/a vault"))
    assert command[0] == "claude"
    assert command[command.index("--permission-mode") + 1] == "manual"
    assert command[command.index("--allowedTools") + 1] == "WebFetch"
    assert command[command.index("--disallowedTools") + 1] == "Bash,Workflow"
    assert command[command.index("--add-dir") + 1] == "/a vault"
    # Nothing turns off MCP servers, skills, or the file tools.
    assert not {"--tools", "--strict-mcp-config", "--disable-slash-commands"} & set(command)
    assert "--add-dir" not in chat.DEFAULT_COMMAND


def test_agent_command_uses_the_setting_unchanged(monkeypatch) -> None:
    monkeypatch.setenv("EWW_CHAT_COMMAND", "other-agent --flag 'two words'")
    assert chat.agent_command(Path("/a vault")) == ["other-agent", "--flag", "two words"]


def test_session_prompt_cuts_a_very_long_note(vault: Path, monkeypatch) -> None:
    monkeypatch.setattr(chat, "LONGEST_NOTE_CHARACTERS", 20)
    prompt = chat.session_prompt("Ablation", chat.topics(vault)["Ablation"], vault)
    assert "The rest was left out." in prompt
    assert "Remove one part and measure." not in prompt


def test_main_opens_an_exact_topic_with_both_notes(vault: Path, tmp_path: Path) -> None:
    assert chat.main(["ablation"]) == 0
    arguments = (tmp_path / "arguments.txt").read_text()
    assert arguments.startswith("--append-system-prompt\n---\n")
    assert "Remove one part and measure." in arguments and "The lesson text." in arguments
    assert arguments.rstrip().endswith('Start the session on "Ablation".\n---')


def test_main_opens_the_only_topic_that_contains_the_words(vault: Path, tmp_path: Path) -> None:
    assert chat.main(["backprop"]) == 0
    assert "The chain rule, applied." in (tmp_path / "arguments.txt").read_text()


def test_main_returns_the_agent_exit_code(vault: Path, tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setenv("EWW_CHAT_COMMAND", stand_in(tmp_path, exit_code=3))
    assert chat.main(["ablation"]) == 3
    monkeypatch.setenv("EWW_CHAT_COMMAND", str(tmp_path / "no-such-program"))
    assert chat.main(["ablation"]) == 1


def test_main_without_a_topic_shows_every_topic_in_the_picker(vault: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    interactive(monkeypatch, "2")
    assert chat.main([]) == 0
    listed = capsys.readouterr().err
    assert "  1) lesson      Ablation  + definition" in listed and "  4) definition  Causal inference" in listed
    assert "The chain rule, applied." in (tmp_path / "arguments.txt").read_text()


def test_main_narrows_the_picker_to_topics_that_match(vault: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    interactive(monkeypatch, "1")
    assert chat.main(["causal"]) == 0
    listed = capsys.readouterr().err
    assert '2 topics match "causal"' in listed
    assert "Ablation" not in listed.split("topics match")[1].split("starting")[0]
    assert "Nodes and arrows." in (tmp_path / "arguments.txt").read_text()


def test_main_shows_every_topic_when_none_matches(vault: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    interactive(monkeypatch, "q")
    assert chat.main(["zzyzx"]) == 0
    listed = capsys.readouterr().err
    assert 'no topic matches "zzyzx"' in listed and "  3) definition  Causal graph" in listed
    assert not (tmp_path / "arguments.txt").exists()


def test_main_prints_the_list_when_the_terminal_is_not_interactive(vault: Path, tmp_path: Path, monkeypatch, capsys) -> None:
    monkeypatch.setattr(chat.sys.stdin, "isatty", lambda: False, raising=False)
    assert chat.main([]) == 0
    assert capsys.readouterr().out.splitlines()[0] == "lesson      Ablation  + definition"
    assert chat.main(["zzyzx"]) == 1
    assert not (tmp_path / "arguments.txt").exists()


def test_main_checks_its_arguments_the_vault_and_the_folders(vault: Path, tmp_path: Path, monkeypatch) -> None:
    assert chat.main(["--nope"]) == 2
    assert chat.main(["--help"]) == 0
    write(tmp_path / "bare/.config/eww/vault", f"{tmp_path / 'bare-vault'}\n")
    (tmp_path / "bare-vault").mkdir()
    monkeypatch.setenv("EWW_HOME", str(tmp_path / "bare"))
    assert chat.main(["ablation"]) == 1
    monkeypatch.setenv("EWW_HOME", str(tmp_path / "empty"))
    assert chat.main(["ablation"]) == 1
