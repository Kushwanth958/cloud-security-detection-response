from pathlib import Path
import importlib.util


MODULE_PATH = Path(__file__).parents[1] / "tools" / "validate_rules.py"
SPEC = importlib.util.spec_from_file_location("validate_rules", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(MODULE)


def test_repository_rules_are_valid():
    rules = Path(__file__).parents[1] / "rules"
    assert MODULE.validate_tree(rules) == []


def test_rejects_incomplete_rule(tmp_path):
    bad = tmp_path / "bad.yml"
    bad.write_text("title: Incomplete\nlevel: urgent\n", encoding="utf-8")
    errors = MODULE.validate_tree(tmp_path)
    assert any("missing fields" in error for error in errors)
    assert any("valid UUID" in error for error in errors)
    assert any("unsupported level" in error for error in errors)

