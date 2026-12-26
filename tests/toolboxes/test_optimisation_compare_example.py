"""Regression tests for optimiser comparison example output encoding."""

import json
from pathlib import Path

import pytest

from gprMax.toolboxes.Optimisation.examples.compare_dipole_optimisers import summarise


def test_summarise_writes_comparison_markdown_as_utf8(tmp_path, monkeypatch):
    pytest.importorskip("matplotlib")

    settings = {
        "optimisers": [],
        "dz_m": 0.001,
        "cycles": 100,
        "frequency_tolerance_hz": 1e7,
        "population_size": 6,
    }
    (tmp_path / "comparison-settings.json").write_text(json.dumps(settings), encoding="utf-8")

    target = tmp_path / "comparison.md"
    orig_open = Path.open

    def ascii_default_open(self, mode="r", buffering=-1, encoding=None, errors=None, newline=None):
        if self == target and "b" not in mode and encoding is None:
            encoding = "ascii"
        return orig_open(self, mode, buffering, encoding, errors, newline)

    monkeypatch.setattr(Path, "open", ascii_default_open)
    rows = summarise(tmp_path)

    assert rows == []
    content = target.read_text(encoding="utf-8")
    assert "\u2212" in content
