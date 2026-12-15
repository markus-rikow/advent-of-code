from textwrap import dedent
from typing import NamedTuple

import pytest

from solution import solve_part1, solve_part2


class Case(NamedTuple):
    name: str
    part: int
    data: str
    expected: int | str
    kwargs: dict | None = None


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
    Case(
        "official",
        2,
        OFFICIAL_PART1,
        "12,22",
        {
            "known": {1: (11, 20), 2: (10, 22), 3: (12, 20)},
            "target": 7,
        },
    ),
]

SOLVERS = {1: solve_part1, 2: solve_part2}


@pytest.mark.parametrize("case", CASES, ids=lambda c: f"p{c.part}-{c.name}")
def test_solution(case):
    result = SOLVERS[case.part](dedent(case.data), **(case.kwargs or {}))
    assert result == case.expected
