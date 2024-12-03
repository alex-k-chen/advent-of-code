# day 2: red-nosed reports


def parse(path):
    with open(path) as f:
        return [[int(x) for x in line.split()] for line in f]


def is_safe(levels):
    diffs = [b - a for a, b in zip(levels, levels[1:])]
    if all(1 <= d <= 3 for d in diffs):
        return True
    if all(-3 <= d <= -1 for d in diffs):
        return True
    return False


def is_safe_with_dampener(levels):
    if is_safe(levels):
        return True
    for i in range(len(levels)):
        if is_safe(levels[:i] + levels[i+1:]):
            return True
    return False


if __name__ == "__main__":
    reports = parse("inputs/day02.txt")
    print("part 1:", sum(1 for r in reports if is_safe(r)))
    print("part 2:", sum(1 for r in reports if is_safe_with_dampener(r)))
