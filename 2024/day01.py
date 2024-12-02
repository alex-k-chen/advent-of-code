# day 1: historian hysteria
from collections import Counter


def parse(path):
    left, right = [], []
    with open(path) as f:
        for line in f:
            a, b = line.split()
            left.append(int(a))
            right.append(int(b))
    return left, right


def part1(left, right):
    left = sorted(left)
    right = sorted(right)
    return sum(abs(a - b) for a, b in zip(left, right))


def part2(left, right):
    counts = Counter(right)
    return sum(n * counts[n] for n in left)


if __name__ == "__main__":
    left, right = parse("inputs/day01.txt")
    print("part 1:", part1(left, right))
    print("part 2:", part2(left, right))
