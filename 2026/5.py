#!/usr/bin/env python3

from itertools import product
from collections import deque
import re

f = "tmp.txt"
f = "in/5.txt"

buttons = open(f).readline().strip().split()


def num(display, val):
    if display == "0":
        return val
    return display + val


def mul(display, val):
    return str(int(display) * int(val))


def div(display, val):
    return str(int(display) // int(val))


def repl(display, a, b):
    return display.replace(a, b)


def octal(display):
    return oct(int(display)).replace("0o", "", 1)


def bksp(display):
    display = display[:-1]
    if display == "":
        return "0"
    return display


def op(display, command):
    if match := re.match(r"\[(\d+)\]", command):
        return num(display, *match.groups())
    if match := re.match(r"\[\*(\d+)\]", command):
        return mul(display, *match.groups())
    if match := re.match(r"\[/(\d+)\]", command):
        return div(display, *match.groups())
    if match := re.match(r"\[(\d+)->(\d+)\]", command):
        return repl(display, *match.groups())
    if command == "[oct]":
        return octal(display)
    if command == "[bksp]":
        return bksp(display)
    raise ValueError()


results = set()

for p in product(buttons, repeat=3):
    display = "0"
    for i in p:
        display = op(display, i)
    if display != "0":
        results.add(int(display))

print(sum(results))

# part 2
results = set()

q = deque(("0", b) for b in buttons)
while q:
    disp, o = q.popleft()
    ndisp = op(disp, o)

    if ndisp in results or len(ndisp) > 4:
        continue

    results.add(ndisp)

    for b in buttons:
        q.append((ndisp, b))

print(sum(int(i) for i in results))
