from itertools import combinations


def count_squares(input: list[str]) -> int:
    squares = 0
    length = len(input)
    i = 0
    for line in input:
        possible = []
        for idx in range(len(line)):
            if line[idx] == "#":
                possible.append(idx)
        for x,y in combinations(possible,2):
            diff = abs(x-y)
            if i+diff < length:
                if input[i+diff][x] == "#" and input[i+diff][y] == "#":
                    squares += 1
        i+=1
    return squares


def count_rotated_squares(input: list[str]) -> int:
    squares = 0
    l = len(input)
    i = 0
    points = set()
    for line in input:    
        for idx in range(len(line)):
            if line[idx] == "#":
                points.add((i,idx))
        i+=1
    for x,y in combinations(points,2):
        if y > x: x, y = y, x
        diff = (y[0]-x[0], y[1]-x[1])
        diff_perpen = (-diff[1], diff[0])
        x_add_per = (x[0]+diff_perpen[0],x[1]+diff_perpen[1])
        y_add_per = (y[0]+diff_perpen[0],y[1]+diff_perpen[1])
        if (x_add_per[0],x_add_per[1]) in points and (y_add_per[0],y_add_per[1]) in points:
            squares += 1
    return squares // 2


def solve_part1(text: str) -> int:
    lines = [line for line in text.splitlines() if line.strip()]
    return count_squares(lines)


def solve_part2(text: str) -> int:
    lines = [line for line in text.splitlines() if line.strip()]
    return count_rotated_squares(lines)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    solvers = {"1": solve_part1, "2": solve_part2}
    part = sys.argv[1] if len(sys.argv) > 1 else "1"
    text = Path(__file__).with_name("input.txt").read_text()
    print(solvers[part](text))
