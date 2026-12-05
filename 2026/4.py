#!/usr/bin/env python3

f = "tmp.txt"
f = "in/4.txt"


def fits_period(barcode, period):
    slots = [None] * period

    for index, color in enumerate(barcode):
        if color == "?":
            continue

        slot = index % period
        if slots[slot] is not None and slots[slot] != color:
            return False
        slots[slot] = color

    return True


def min_instructions(barcode):
    for period in range(1, len(barcode)):
        if fits_period(barcode, period):
            return period
    return len(barcode)


assert fits_period("?rv", 2)
assert not fits_period("?rv", 1)
assert min_instructions("rgb") == 3
assert min_instructions("???") == 1

instructions = 0
for l in open(f):
    instructions += min_instructions(l.strip())
print(instructions)

l = open(f).read().replace("\n", "")
print(min_instructions(l))
