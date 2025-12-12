import timeit
from src.parsing import readlines

# C = 10 # num connections
C = 1000
# lines = readlines("data/aoc25_day8_example.txt")
lines = readlines("data/aoc25_day8_input.txt")
coords = [[int(item) for item in line.split(",")] for line in lines]
# print(coords)

def euclidian(p): 
    return sum([i**2 for i in p])**0.5

def list_subtract(l1, l2) -> list:
    assert len(l1) == len(l2)
    return [l1[i] - l2[i] for i in range(len(l1))]

i_j_dist = []
for i in range(len(coords)):
    for j in range(i+1, len(coords)):
        i_j_dist.append([i, j, euclidian(list_subtract(coords[i], coords[j]))])

sorted_i_j_dist = sorted(i_j_dist, key=lambda x: x[2])

firstC = sorted_i_j_dist[:C]

class Sets:
    def __init__(self, points: list[list[int]]) -> None:
        self.points = points
        self.groups = list(range(len(points)))

    def union(self, p1_idx: int, p2_idx: int) -> None:
        group1 = self.groups[p1_idx]
        group2 = self.groups[p2_idx]
        if group1 != group2: # check is technicaly redundant
            # iterate over groups and set all group2 to group1
            for idx, group in enumerate(self.groups):
                if group == group2:
                    self.groups[idx] = group1

    def group_sizes_descending(self) -> list[int]:
        unique = set(self.groups)
        counts = [self.groups.count(group) for group in unique]
        return sorted(counts, reverse=True)
    
    def is_one_group(self) -> bool:
        return len(set(self.groups)) == 1



def part1():
    state = Sets(coords)
    for i, j, _ in firstC:
        state.union(int(i), int(j))

    top3 = state.group_sizes_descending()[:3]
    print(top3)
    print("multiplied top 3 =", top3[0]*top3[1]*top3[2])

part1()

def part2():
    state = Sets(coords)
    for connection in sorted_i_j_dist:
        i, j, _ = connection
        state.union(int(i), int(j))
        if state.is_one_group():
            break

    print(coords[int(i)][0], coords[int(j)][0])
    print(coords[int(i)][0]*coords[int(j)][0])

part2()
