def find_to_replace(candidates, counts, compare):
    extreme = candidates[0]
    for candidate in candidates:
        if compare(counts[extreme], counts[candidate]):
            extreme = candidate
    return extreme


def three_extreme(ids: list[int], compare):
    counts = {}
    for identifier in ids:
        if identifier not in counts:
            counts[identifier] = 1
        else:
            counts[identifier] += 1

    selected = []
    for candidate, count in counts.items():
        if len(selected) != 3:
            selected.append(candidate)
        else:
            to_replace = find_to_replace(selected, counts, compare)
            if compare(count, counts[to_replace]):
                selected.remove(to_replace)
                selected.append(candidate)

    return selected[0] * selected[1] * selected[2]


def solve_part1(text: str) -> int:
    ids = [int(line) for line in text.splitlines() if line.strip()]
    return three_extreme(ids, lambda a,b: a>b)


def solve_part2(text: str) -> int:
    ids = [int(line) for line in text.splitlines() if line.strip()]
    return three_extreme(ids, lambda a,b: a<b)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    solvers = {"1": solve_part1, "2": solve_part2}
    part = sys.argv[1] if len(sys.argv) > 1 else "1"
    text = Path(__file__).with_name("input.txt").read_text()
    print(solvers[part](text))
