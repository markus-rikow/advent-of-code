def min_instructions(text:str) -> int:
    for k in range(1,len(text)+1):
            conflict = False
            for start in range(k):
                curr = set(text[start::k])
                if len(curr - {"?"}) > 1:
                    conflict = True
                    break
            if not conflict:
                return k
    raise ValueError


def solve_part1(text: str) -> int:
    return sum(min_instructions(line) for line in text.splitlines())


def solve_part2(text: str) -> int:
    return min_instructions("".join(text.splitlines()))


if __name__ == "__main__":
    import sys
    from pathlib import Path

    solvers = {"1": solve_part1, "2": solve_part2}
    part = sys.argv[1] if len(sys.argv) > 1 else "1"
    text = Path(__file__).with_name("input.txt").read_text()
    print(solvers[part](text))
