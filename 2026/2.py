#!/usr/bin/env python3

from collections import Counter
from itertools import cycle, islice

waypoints = cycle("roygbv")

programm = open("tmp.txt").read().strip()
programm = open("in/2.txt").read().strip()

waypoints.__next__()
distance = 0

for n in programm:
    for s in waypoints:
        distance += 1
        if s == n:
            break

print(distance)


waypoints = cycle(reversed("roygbv"))
priorities = {}

for x in reversed("roygbv"):
    priorities[x] = "".join(islice(waypoints, 6))
    waypoints.__next__()

steps = Counter(programm)
pos = "r"

distance = 0

while True:
    if steps.total() == 0:
        break

    for i, c in enumerate(priorities[pos]):
        w = 6 - i
        if steps[c] > 0:
            steps[c] -= 1
            pos = c
            distance += w
            break

print(distance)
