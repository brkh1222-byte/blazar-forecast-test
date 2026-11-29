"""The headline numbers printed in both paper versions must equal the values in results/."""
import importlib.util
from pathlib import Path


def test_abstract_and_conclusions_match_the_result_files():
    path = Path(__file__).resolve().parents[1] / "scripts/check_paper_numbers.py"
    spec = importlib.util.spec_from_file_location("check_paper_numbers", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(verbose=False) == []
