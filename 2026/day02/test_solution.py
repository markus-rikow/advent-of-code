from typing import NamedTuple
import pytest

from solution import solve_part1, solve_part2


class Case(NamedTuple):
    name: str
    part: int
    data: str
    expected: int


CASES = [
    Case("example-basic", 1, "rr", 12),
    Case("example1", 1, "roygbv", 11),
    Case("example2", 1, "vbgyor", 30),
    Case("example3", 1, "vvvvvv", 35),
    Case("example4", 1, "obbvb", 16),
    Case("part2-1", 2, "vrvbvg", 33),
    Case("part2-2", 2, "groovyyoyo", 55),
    Case("part2-3", 2, "roygbvroygbvroygbv", 103),
    Case("part2-4", 2, "rybryb", 32),
]

SOLVERS = {1: solve_part1, 2: solve_part2}


@pytest.mark.parametrize("case", CASES, ids=lambda c: f"p{c.part}-{c.name}")
def test_solution(case):
    assert SOLVERS[case.part](case.data) == case.expected
