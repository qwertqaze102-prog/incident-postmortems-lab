import pathlib
import sys
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from error_budget import calculate  # noqa: E402


def test_ninety_nine_nine_30_days():
    r = calculate(99.9, 30, bad_minutes=21.6)
    assert r["budget_minutes"] == 43.2
    assert r["remaining_minutes"] == 21.6
    assert r["consumed_percent"] == 50.0
    assert r["freeze_recommended"] is False


def test_budget_exhausted_triggers_freeze():
    r = calculate(99.95, 30, bad_minutes=30.0)
    assert r["budget_minutes"] == 21.6
    assert r["remaining_minutes"] == 0.0
    assert r["freeze_recommended"] is True


def test_invalid_inputs():
    with pytest.raises(ValueError):
        calculate(100.0, 30)
    with pytest.raises(ValueError):
        calculate(99.9, 0)
