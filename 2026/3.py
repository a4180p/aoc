#!/usr/bin/env python3

# f = "tmp.txt"
f = "in/3.txt"

m = [l.strip() for l in open(f).readlines()]

sz = len(m)


# part 1
squares = 0
for y, l in enumerate(m[:-1]):
    positions = [i for i, s in enumerate(l) if s == "#"]
    for i, j in enumerate(positions[:-1]):
        for k in positions[i + 1 :]:
            edge = k - j
            if y + edge >= sz:
                continue
            squares += m[y + edge][k] == m[y + edge][j] == "#"
print(squares)

# part 2
squares = 0


for y, l in enumerate(m[:-1]):
    for x, s in enumerate(l[:-1]):
        if s != "#":
            continue
        for yy in range(y, min(sz, y + x + 1)):
            for xx in range(x + 1, sz):
                if m[yy][xx] == "#":
                    dx, dy = xx - x, yy - y
                    if yy + dx >= sz:
                        continue
                    squares += m[y + dx][x - dy] == m[yy + dx][xx - dy] == "#"
print(squares)
