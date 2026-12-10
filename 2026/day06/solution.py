from collections import defaultdict
import math

def build_grid(text: str) -> dict[int, set[int]]:
    neighbors = defaultdict(set)
    for line in text.splitlines():
        first, *rest = (int(x) for x in line.replace("-",",").split(","))
        for other in rest:
            neighbors[first].add(other)
            neighbors[other].add(first)
    return neighbors


def bfs(start: int, neighbors: dict[int,set[int]]) -> dict[int, int]:
    dist = {start: 0}
    queue = [start]
    while queue:
        curr = queue.pop(0)
        for neigh in neighbors[curr]:
            if neigh in dist: continue
            dist[neigh] = dist[curr]+1
            queue.append(neigh)
    return dist


def solve_part1(text: str) -> int:
    neighbors = build_grid(text)
    middle_dist = math.isqrt(len(neighbors)) - 1

    cdist = []
    for k,v in neighbors.items():
        if len(v) == 2:
            cdist.append(bfs(k, neighbors))

    for k,v in cdist[0].items():
        if v == middle_dist and cdist[1][k] == middle_dist and cdist[2][k] == middle_dist:
            return k
    return -1


def solve_part2(text: str) -> int:
    return 0


if __name__ == "__main__":
    import sys
    from pathlib import Path

    solvers = {"1": solve_part1, "2": solve_part2}
    part = sys.argv[1] if len(sys.argv) > 1 else "1"
    text = Path(__file__).with_name("input.txt").read_text()
    print(solvers[part](text))
