# day 4: ceres search


def parse(path):
    with open(path) as f:
        return [line.rstrip("\n") for line in f]


DIRS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def part1(grid):
    rows, cols = len(grid), len(grid[0])
    count = 0
    word = "XMAS"
    for r in range(rows):
        for c in range(cols):
            for dr, dc in DIRS:
                ok = True
                for i, ch in enumerate(word):
                    nr, nc = r + dr * i, c + dc * i
                    if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] != ch:
                        ok = False
                        break
                if ok:
                    count += 1
    return count


def part2(grid):
    rows, cols = len(grid), len(grid[0])
    count = 0
    for r in range(1, rows - 1):
        for c in range(1, cols - 1):
            if grid[r][c] != "A":
                continue
            d1 = grid[r-1][c-1] + grid[r+1][c+1]
            d2 = grid[r-1][c+1] + grid[r+1][c-1]
            if d1 in ("MS", "SM") and d2 in ("MS", "SM"):
                count += 1
    return count


if __name__ == "__main__":
    grid = parse("inputs/day04.txt")
    print("part 1:", part1(grid))
    print("part 2:", part2(grid))
