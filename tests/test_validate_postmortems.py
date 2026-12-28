import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from validate_postmortems import main, validate_file  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_example_and_template_pass():
    assert validate_file(ROOT / "examples" / "2026-10-checkout-502.md") == []
    assert validate_file(ROOT / "templates" / "postmortem-template.md") == []


def test_missing_sections_reported(tmp_path):
    bad = tmp_path / "bad.md"
    bad.write_text("# Wrong Title\n\n## Summary\nShort note.\n", encoding="utf-8")
    errs = validate_file(bad)
    assert any("title heading" in e for e in errs)
    assert any("Timeline" in e for e in errs)
    assert any("Root cause" in e for e in errs)
    assert any("Action items" in e for e in errs)
    assert any("Severity:" in e for e in errs)


def test_cli_exit_codes(tmp_path):
    good = ROOT / "examples" / "2026-10-checkout-502.md"
    bad = tmp_path / "incomplete.md"
    bad.write_text("# Incident Postmortem: Incomplete\n", encoding="utf-8")
    assert main([str(good)]) == 0
    assert main([str(bad)]) == 1
