"""CLI smoke tests."""

from __future__ import annotations

import json
from pathlib import Path

from audio_file_pitch_detector.cli import main


def test_cli_human(a4_wav: Path, capsys):
    code = main([str(a4_wav), "--no-max-duration"])
    assert code == 0
    out = capsys.readouterr().out
    assert "Most common note" in out
    assert "A4" in out


def test_cli_json(a4_wav: Path, capsys):
    code = main([str(a4_wav), "--json", "--no-max-duration"])
    assert code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["most_common_note"] == "A4"
    assert "contour" not in payload


def test_cli_json_contour(a4_wav: Path, capsys):
    code = main([str(a4_wav), "--contour", "--no-max-duration"])
    assert code == 0
    payload = json.loads(capsys.readouterr().out)
    assert isinstance(payload["contour"], list)
    assert payload["contour"]
