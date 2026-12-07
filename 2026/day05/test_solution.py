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
[9] [*9] [/2] [1->9] [oct] [bksp]
"""

CASES = [
    Case("official", 1, OFFICIAL_PART1, 4268),
    Case("official", 2, OFFICIAL_PART1, 35332647),
]

SOLVERS = {1: solve_part1, 2: solve_part2}


@pytest.mark.parametrize("case", CASES, ids=lambda c: f"p{c.part}-{c.name}")
def test_solution(case):
    assert SOLVERS[case.part](dedent(case.data)) == case.expected
