import math
from collections import defaultdict


def build_grid(text: str) -> dict[int, set[int]]:
    neighbors = defaultdict(set)
    for line in text.splitlines():
        first, *rest = (int(x) for x in line.replace("-", ",").split(","))
        for other in rest:
            neighbors[first].add(other)
            neighbors[other].add(first)
    return neighbors


def bfs(start: int, neighbors: dict[int, set[int]]) -> dict[int, int]:
    dist = {start: 0}
    queue = [start]
    while queue:
        curr = queue.pop(0)
        for neigh in neighbors[curr]:
            if neigh in dist:
                continue
            dist[neigh] = dist[curr] + 1
            queue.append(neigh)
    return dist


def solve_part1(text: str) -> int:
    neighbors = build_grid(text)
    middle_dist = math.isqrt(len(neighbors)) - 1

    cdist = []
    for k, v in neighbors.items():
        if len(v) == 2:
            cdist.append(bfs(k, neighbors))

    for k, v in cdist[0].items():
        if (
            v == middle_dist
            and cdist[1][k] == middle_dist
            and cdist[2][k] == middle_dist
        ):
            return k
    return -1


DEFAULT_KNOWN = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
DEFAULT_TARGET = 2026


def solve_part2(
    text: str,
    known: dict[int, tuple[int, int]] = DEFAULT_KNOWN,
    target: int = DEFAULT_TARGET,
) -> str:

    neighbors = build_grid(text)
    n = math.isqrt(len(neighbors))
    corners = [k for k, v in neighbors.items() if len(v) == 2]

    c1 = corners[0]
    d1 = bfs(c1, neighbors)
    c2 = next(c for c in corners if c != c1 and d1[c] == n - 1)
    d2 = bfs(c2, neighbors)

    positions = {}
    for node in neighbors:
        positions[node] = (
            (d1[node] + d2[node] - (n - 1)) // 2,
            (d1[node] - d2[node] + (n - 1)) // 2,
        )

    transforms = [
        lambda r, c: (r, c),
        lambda r, c: (r, -c),
        lambda r, c: (-r, c),
        lambda r, c: (-r, -c),
        lambda r, c: (c, r),
        lambda r, c: (c, -r),
        lambda r, c: (-c, r),
        lambda r, c: (-c, -r),
    ]

    p1, p2, p3 = positions[1], positions[2], positions[3]
    k1, k2, k3 = known[1], known[2], known[3]
    for transform in transforms:
        t1 = transform(*p1)
        t2 = transform(*p2)
        t3 = transform(*p3)

        shift = (k1[0] - t1[0], k1[1] - t1[1])
        shifted_t2 = (t2[0] + shift[0], t2[1] + shift[1])
        shifted_t3 = (t3[0] + shift[0], t3[1] + shift[1])
        if shifted_t2 == k2 and shifted_t3 == k3:
            trow, tcol = transform(*positions[target])
            return f"{trow + shift[0]},{tcol + shift[1]}"

    raise ValueError("no match")


if __name__ == "__main__":
    import sys
    from pathlib import Path

    solvers = {"1": solve_part1, "2": solve_part2}
    part = sys.argv[1] if len(sys.argv) > 1 else "1"
    text = Path(__file__).with_name("input.txt").read_text()
    print(solvers[part](text))
