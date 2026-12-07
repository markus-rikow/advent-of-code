from itertools import product
from collections.abc import Sequence


def decode(input: Sequence[str]) -> int:
    total = 0
    for element in input:
        element = element[1:-1]
        if element == "bksp":
            total //= 10
        elif element.isdigit():
            total *= 10
            total += int(element)
        elif element[0] == "*":
            total *= int(element[1])
        elif element[0] == "/":
            total //= int(element[1])
        elif element == "oct":
            total = int(oct(total)[2:])
        elif element[1] == "-":
            total = int(str(total).replace(element[0], element[3]))
    return total


def three_buttons(text: str)-> int:
    total = 0
    numbers = set([0])
    presses = text.split()
    for combi in product(presses, repeat=3):
        numbers.add(decode(combi))
    total = sum(numbers)
    return total


def solve_part1(text: str) -> int:
    return three_buttons(text)


def apply(number:int, op: str) -> int:
    op = op[1:-1]
    if op == "bksp":
        return number // 10
    elif op.isdigit():
        return (number*10)+int(op)
    elif op[0] == "*":
        return number * int(op[1])
    elif op[0] == "/":
        return number // int(op[1])
    elif op == "oct":
        return int(oct(number)[2:])
    elif op[1] == "-":
        return int(str(number).replace(op[0], op[3]))
    raise ValueError


def solve_part2(text: str) -> int:
    operations = text.split()
    checked = set() # better to consider as discovered/added to stack
    stack = [0]
    while stack:
        number = stack.pop()
        for op in operations:
            new = apply(number, op)
            if new > 9999 or new in checked:
                continue
            stack.append(new)
            checked.add(new)            
    return sum(checked)


# def step(number: int, checked: set[int], stack:list[int], operations: Sequence[str]):
#     checked.add(number)
#     for op in operations:
#         op = op[1:-1]
#         if op == "bksp":
#             new = number // 10
#             if new not in checked and new not in stack:
#                 stack.append(new)
#         elif op.isdigit():
#             new = (number*10)+int(op)
#             if new >9999: continue
#             if new not in checked and new not in stack:
#                 stack.append(new)
#         elif op[0] == "*":
#             new = number*int(op[1])
#             if new > 9999: continue
#             if new not in checked and new not in stack:
#                 stack.append(new)
#         elif op[0] == "/":
#             new = number // int(op[1])
#             if new not in checked and new not in stack:
#                 stack.append(new)
#         elif op == "oct":
#             new = int(oct(number)[2:])
#             if new > 9999: continue
#             if new not in checked and new not in stack:
#                 stack.append(new)
#         elif op[1] == "-":
#             new = int(str(number).replace(op[0], op[3]))
#             if new not in checked and new not in stack:
#                 stack.append(new)


# def solve_part2(text: str) -> int:
#     operations = text.split()
#     checked = set()
#     stack = [0]
#     while stack:
#         step(stack.pop(), checked, stack, operations)
#     return sum(checked)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    solvers = {"1": solve_part1, "2": solve_part2}
    part = sys.argv[1] if len(sys.argv) > 1 else "1"
    text = Path(__file__).with_name("input.txt").read_text()
    print(solvers[part](text))
