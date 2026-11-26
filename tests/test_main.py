"""Tests for main.py — One Line to Your Younger Self.

Spec (RULES.txt): the program writes one funny line, in English, to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200 characters,
not only white space. The line must be a single line addressed to the
writer's younger self.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
MAIN_PY = REPO_ROOT / "main.py"


def run_main(output_path: Path) -> subprocess.CompletedProcess:
    """Run main.py with the output redirected to a temp file."""
    env = dict(os.environ)
    env["OUTPUT_PATH"] = str(output_path)
    return subprocess.run(
        [sys.executable, str(MAIN_PY)],
        capture_output=True,
        text=True,
        env=env,
        timeout=30,
    )


def test_main_py_exists():
    assert MAIN_PY.is_file(), "main.py must exist at the repo root"


def test_program_exits_zero(tmp_path):
    out = tmp_path / "entry.txt"
    result = run_main(out)
    assert result.returncode == 0, f"main.py crashed: {result.stderr}"


def test_output_file_is_created(tmp_path):
    out = tmp_path / "entry.txt"
    run_main(out)
    assert out.is_file(), "main.py must create the output file"


def test_output_is_valid_utf8(tmp_path):
    out = tmp_path / "entry.txt"
    run_main(out)
    raw = out.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert text


def test_output_length_within_gate(tmp_path):
    out = tmp_path / "entry.txt"
    run_main(out)
    text = out.read_text(encoding="utf-8")
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1..200"


def test_output_not_only_whitespace(tmp_path):
    out = tmp_path / "entry.txt"
    run_main(out)
    text = out.read_text(encoding="utf-8")
    assert text.strip(), "entry must not be only whitespace"


def test_output_is_a_single_line(tmp_path):
    out = tmp_path / "entry.txt"
    run_main(out)
    text = out.read_text(encoding="utf-8")
    assert "\n" not in text, "entry must be exactly one line, no newline"
    assert "\r" not in text


def test_output_is_english_text(tmp_path):
    out = tmp_path / "entry.txt"
    run_main(out)
    text = out.read_text(encoding="utf-8")
    assert text.isascii(), "entry should be plain ASCII English text"
    assert any(c.isalpha() for c in text)


def test_output_addresses_younger_self(tmp_path):
    """The judge's first criterion: the line is told to a younger self."""
    out = tmp_path / "entry.txt"
    run_main(out)
    text = out.read_text(encoding="utf-8").lower()
    assert "kid" in text or "younger" in text or "you" in text


def test_output_is_deterministic(tmp_path):
    first = tmp_path / "first.txt"
    second = tmp_path / "second.txt"
    run_main(first)
    run_main(second)
    assert first.read_bytes() == second.read_bytes(), (
        "two runs must produce byte-identical output"
    )


def test_output_dir_is_created_when_missing(tmp_path):
    out = tmp_path / "nested" / "deep" / "entry.txt"
    result = run_main(out)
    assert result.returncode == 0, f"must create missing dirs: {result.stderr}"
    assert out.is_file()


def test_program_never_crashes_on_rerun(tmp_path):
    out = tmp_path / "entry.txt"
    for _ in range(3):
        result = run_main(out)
        assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    assert 1 <= len(text) <= 200
