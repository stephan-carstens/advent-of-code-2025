from collections import deque, namedtuple
import re

import numpy as np
from src.parsing import readlines


# lines = readlines("data/aoc25_day10_example.txt")
lines = readlines("data/aoc25_day10_input.txt")

# parse
required_lights = []
btns = []
jolts = []
for line in lines:
    items = line.split()

    light_state = 0x0
    for i, c in enumerate(items[0][1:-1]):
        if c == "#":
            light_state |= 0x1 << i

    line_buttons = []
    for btn in items[1:-1]:
        bitbtn = 0x0
        for c in btn.strip("()").split(","):
            bitbtn |= 0x1 << int(c)
        line_buttons.append(bitbtn)
    js = [int(c) for c in items[-1].strip("{}\n").split(",")]

    required_lights.append(light_state)
    btns.append(line_buttons)
    jolts.append(js)

print(required_lights)
print(btns)
print(jolts)


def minimum_btn_press(start_state: int, btns: list[int]) -> int:
    """use bfs and bit boards to get the light state to 0x0 in as few moves as possible.
    return the # of button presses used in the shortest path and keep track of visited positions.
    """
    queue = deque()
    queue.append((start_state, 0))
    visited = set()

    while len(queue):
        state, cur_lvl = queue.popleft()
        if state == 0:
            return cur_lvl

        for btn in btns:
            new_state = state.__xor__(btn)
            if new_state not in visited:
                queue.append((new_state, cur_lvl + 1))
                visited.add(state)


total_btn_press = 0
for i, (req_lights_i, btns_i, jolts_i) in enumerate(zip(required_lights, btns, jolts)):
    presses = minimum_btn_press(req_lights_i, btns_i)

    print(f"{i}: {presses=}")
    total_btn_press += presses
print(total_btn_press)
