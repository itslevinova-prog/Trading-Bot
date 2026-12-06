"""The four Daytrading-Lab hypotheses load and expose their preregistered variants."""

import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "user_data" / "strategies"))


@pytest.mark.parametrize("module", ["H_032", "H_033", "H_034", "H_035", "H_036", "H_037", "H_038", "H_039", "H_041"])
def test_strategy_imports_with_two_variants(module):
    loaded = importlib.import_module(module)
    assert sorted(loaded.VARIANTS) == ["v1", "v2"]
    strategy = getattr(loaded, module)
    assert -0.30 <= strategy.stoploss < 0
    assert strategy.minimal_roi == {"0": 100.0}
