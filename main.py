"""64-Maze Blitz solver: integer wavefront dilation with a corridor exit.

Each maze is packed into a single Python int, one bit per cell, with a
zero separator bit between rows so a horizontal shift can never wrap
into the next row.  The BFS frontier is also one int; expanding it by
one step is four shifts and three ORs, all executed in C on the whole
grid at once.  The Python loop runs once per BFS layer, not per cell,
which is unbeatable while the wavefront is wide.

The one shape dilation handles badly is a long corridor (serpentine,
spiral, perfect maze): thousands of layers, each carrying a frontier
of one or two cells, still paying for shifts of the whole grid int.
So when the search is already deep and the frontier has stayed tiny,
the solver converts the unvisited mask to a flat bytearray and finishes
with a plain per-cell BFS, whose cost is proportional to the cells
actually left rather than layers times grid size.
"""

import os
import sys

# '.' -> '1', '#' -> '0', 'S' -> '1', 'E' -> '1'
_TO_BITS = bytes.maketrans(b".#SE", b"1011")
# packed-mask bits back to a byte grid: '0' -> '#', '1' -> '.'
_TO_GRID = bytes.maketrans(b"01", b"#.")

_SWITCH_DEPTH = 256
_SWITCH_FRONTIER = 3


def solve_batch(data):
    tokens = data.split()
    if not tokens:
        return []
    total = int(tokens[0])
    answers = []
    pos = 1
    for _ in range(total):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        grid = tokens[pos + 2 : pos + 2 + rows]
        pos += 2 + rows
        answers.append(solve_one(grid, rows, cols))
    return answers


def solve_one(grid, rows, cols):
    width = cols + 1  # one separator bit per row
    start_r = start_c = goal_r = goal_c = -1
    for r, row in enumerate(grid):
        c = row.find(83)  # 'S'
        if c >= 0:
            start_r, start_c = r, c
        c = row.find(69)  # 'E'
        if c >= 0:
            goal_r, goal_c = r, c
    bits = b"0".join(row.translate(_TO_BITS) for row in grid)
    free = int(bits, 2)
    # Bit positions count from the least significant end of the packed
    # string, so mirror the row-major index.
    top = len(bits) - 1
    frontier = 1 << (top - (start_r * width + start_c))
    target = 1 << (top - (goal_r * width + goal_c))
    free ^= frontier
    manhattan = abs(goal_r - start_r) + abs(goal_c - start_c)
    dist = 0
    w = width
    while frontier:
        nxt = (
            (frontier << 1)
            | (frontier >> 1)
            | (frontier << w)
            | (frontier >> w)
        ) & free
        dist += 1
        # Arrival needs at least the Manhattan distance and matching
        # parity, so the target test only runs on layers that can hit.
        if dist >= manhattan and (dist - manhattan) & 1 == 0 and nxt & target:
            return dist
        free ^= nxt
        frontier = nxt
        if dist == _SWITCH_DEPTH and frontier.bit_count() <= _SWITCH_FRONTIER:
            return finish_on_bytes(free, frontier, top, width, goal_r, goal_c, dist)
    return -1


def finish_on_bytes(free, frontier, top, width, goal_r, goal_c, dist):
    """Per-cell BFS on a flat bytearray, seeded with the live frontier.

    The packed layout already has a wall separator at each row end;
    adding one wall row above and below makes the four neighbour
    offsets (+-1, +-width) safe everywhere with no bounds checks.
    Visited cells are overwritten with '#' as they are queued.
    """
    packed = format(free, "b").zfill(top + 1).encode().translate(_TO_GRID)
    grid = bytearray(b"#" * width + packed + b"#" * width)
    goal = width + goal_r * width + goal_c
    queue = []
    f = frontier
    while f:
        low = f & -f
        queue.append(width + (top - (low.bit_length() - 1)))
        f ^= low
    head = 0
    while head < len(queue):
        layer_end = len(queue)
        dist += 1
        while head < layer_end:
            p = queue[head]
            head += 1
            nb = p + 1
            if grid[nb] != 35:
                if nb == goal:
                    return dist
                grid[nb] = 35
                queue.append(nb)
            nb = p - 1
            if grid[nb] != 35:
                if nb == goal:
                    return dist
                grid[nb] = 35
                queue.append(nb)
            nb = p + width
            if grid[nb] != 35:
                if nb == goal:
                    return dist
                grid[nb] = 35
                queue.append(nb)
            nb = p - width
            if grid[nb] != 35:
                if nb == goal:
                    return dist
                grid[nb] = 35
                queue.append(nb)
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                answers = solve_batch(fh.read())
            out_name = name[:-3] + ".out"
            with open(os.path.join(out_dir, out_name), "w") as fh:
                fh.write("\n".join(map(str, answers)) + "\n")
    else:
        answers = solve_batch(sys.stdin.buffer.read())
        sys.stdout.write("\n".join(map(str, answers)) + "\n")


if __name__ == "__main__":
    main()
