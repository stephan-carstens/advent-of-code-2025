import numpy as np
from src.parsing import readlines


lines = readlines("data/aoc25_day3_input.txt")
# lines = readlines("data/aoc25_day3_example.txt")
arr = np.array([[int(c) for c in line.strip()] for line in lines])


def part1():
    total_joltage = 0
    for r in arr:
        tens_idx = np.argmax(r[:-1])
        tens = r[tens_idx]*10 # left int must be maximal, and cannot be the last int
        ones = np.max(r[tens_idx+1:])

        row_joltage = ones+tens
        total_joltage += row_joltage
    print(total_joltage)


def part2():
    joltage_per_row = np.zeros(arr.shape[0], dtype=int)
    for a_i, r in enumerate(arr):
        to_assign = 12
        chosen_idxs = np.array([-1]*to_assign, dtype=int)
        for i in range(to_assign): # 0..11
            start_idx = int(max(chosen_idxs))+1
            end_idx = -(to_assign-(i+1))
            if i == to_assign-1: # last assignment
                end_idx = r.shape[0]
            chosen_idxs[i] = np.argmax(r[start_idx:end_idx])+start_idx
        joltage_per_row[a_i] = sum([r[r_idx]*10**(to_assign-1-i) for i, r_idx in enumerate(chosen_idxs)])
    print(joltage_per_row)
    total_joltage = sum(joltage_per_row)
    print(total_joltage)
part2()
