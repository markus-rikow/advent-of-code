from collections import Counter

COLOR_POSITIONS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}
MAX_DIST_ORDER = "rvbgyo"


def dist(colors: str) -> int:
    distance = COLOR_POSITIONS[colors[0]]
    if distance == 0:
        distance = 6
    for idx in range(1, len(colors)):
        step = (COLOR_POSITIONS[colors[idx]] - COLOR_POSITIONS[colors[idx - 1]]) % 6
        if step == 0:
            step = 6
        distance += step
    return distance


def rearrange(colors: str) -> str:
    counts = Counter(colors)
    new_colors = "".join(color * counts[color] for color in MAX_DIST_ORDER)

    assert len(colors) == len(new_colors)
    return new_colors


def solve_part1(colors: str) -> int:
    return dist(colors)


def solve_part2(colors: str) -> int:
    return dist(rearrange(colors))


if __name__ == "__main__":
    import sys
    from pathlib import Path

    solvers = {"1": solve_part1, "2": solve_part2}
    part = sys.argv[1] if len(sys.argv) > 1 else "1"
    colors = Path(__file__).with_name("input.txt").read_text().strip()
    print(solvers[part](colors))