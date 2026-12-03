from typing import NamedTuple
import pytest

from solution import solve_part1, solve_part2


class Case(NamedTuple):
    name: str
    part: int
    data: str
    expected: int


OFFICIAL = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

CASES = [
    Case("official", 1, OFFICIAL, 186276),
    Case("three-distinct", 1, "5\n9\n12\n", 540),
    Case("small-repeats", 1, "11\n11\n11\n22\n22\n33\n33\n44\n", 7986),
    Case("official", 2, OFFICIAL, 193050),
    Case("three-distinct", 2, "5\n9\n12\n", 540),
]

SOLVERS = {1: solve_part1, 2: solve_part2}


@pytest.mark.parametrize("case", CASES, ids=lambda c: f"p{c.part}-{c.name}")
def test_solution(case):
    assert SOLVERS[case.part](case.data) == case.expected
