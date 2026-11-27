import subprocess
import sys
from pathlib import Path

import pytest


SCRIPT = Path(__file__).resolve().parents[1] / "pytest.py"


@pytest.mark.parametrize(
    ("a", "b", "operator", "expected"),
    [
        (4, 3, "+", "7"),
        (4, 3, "-", "1"),
        (4, 3, "*", "12"),
        (4, 2, "/", "2.0"),
        (4, 3, "%", "1"),
        (4, 3, "^", "Invalid Input"),
    ],
)
def test_calculator(a, b, operator, expected):
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=f"{a}\n{b}\n{operator}\n",
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout.strip() == expected
