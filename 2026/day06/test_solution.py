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
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

CASES = [
    Case("official", 1, OFFICIAL_PART1, 6),
]

SOLVERS = {1: solve_part1, 2: solve_part2}


@pytest.mark.parametrize("case", CASES, ids=lambda c: f"p{c.part}-{c.name}")
def test_solution(case):
    assert SOLVERS[case.part](dedent(case.data)) == case.expected
