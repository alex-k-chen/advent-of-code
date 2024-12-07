# day 3: mull it over
import re


def part1(text):
    return sum(int(a) * int(b) for a, b in re.findall(r"mul\((\d+),(\d+)\)", text))


def part2(text):
    total = 0
    enabled = True
    for m in re.finditer(r"mul\((\d+),(\d+)\)|do\(\)|don't\(\)", text):
        tok = m.group(0)
        if tok == "do()":
            enabled = True
        elif tok == "don't()":
            enabled = False
        elif enabled:
            total += int(m.group(1)) * int(m.group(2))
    return total


if __name__ == "__main__":
    with open("inputs/day03.txt") as f:
        text = f.read()
    print("part 1:", part1(text))
    print("part 2:", part2(text))
