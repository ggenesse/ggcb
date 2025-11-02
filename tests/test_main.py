"""
Basic tests for GGCB
"""

import ggcb.main


def test_main_runs(capsys):
    """Ensure main() executes without error and prints expected text."""
    ggcb.main.main()
    out, _ = capsys.readouterr()
    assert "GGCB initialized." in out
    assert "Python version:" in out

