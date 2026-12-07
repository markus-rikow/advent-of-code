from textwrap import dedent
from typing import NamedTuple
import pytest

from solution import solve_part1, solve_part2


class Case(NamedTuple):
    name: str
    part: int
    data: str
    expected: int


OFFICIAL_PART1 = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

OFFICIAL_PART2 = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

CASES = [
    Case("example-1", 1, "rgbrgbrgbr", 3),
    Case("example-2", 1, "?rv", 2),
    Case("example-3", 1, "o??v???y", 5),
    Case("example-4", 1, "??bg?v??", 4),
    Case("example-5", 1, "??b?????", 1),
    Case("example-6", 1, "???", 1),
    Case("official", 1, OFFICIAL_PART1, 16),
    Case("official", 2, OFFICIAL_PART2, 16),
]

SOLVERS = {1: solve_part1, 2: solve_part2}


@pytest.mark.parametrize("case", CASES, ids=lambda c: f"p{c.part}-{c.name}")
def test_solution(case):
    assert SOLVERS[case.part](dedent(case.data)) == case.expected
