import timeit
import numpy as np
from src.parsing import readlines

# C = 10 # num connections
C = 1000
# lines = readlines("data/aoc25_day8_example.txt")
lines = readlines("data/aoc25_day8_input.txt")
coords = np.array([[int(item) for item in line.split(",")] for line in lines])
# print(coords)

def calculate_dist_list_comp(X: np.ndarray) -> np.ndarray:
    return np.array([[np.linalg.norm(p1 - p2) for p2 in coords] for p1 in coords]) # N, N, D

def calculate_dist_broadcasting(X):
    # Expand dims to create (N, 1, D) and (1, N, D)
    # Resulting difference tensor is (N, N, D)
    diff = X[:, np.newaxis, :] - X[np.newaxis, :, :]
    
    # Square, sum over last axis, and sqrt
    return np.sqrt(np.sum(diff**2, axis=-1))

def calculate_distance_quadratic_expansion(X: np.ndarray) -> np.ndarray:
    """
    ||a - b||^2 = ||a||^2 + ||b||^2 - 2(a . b)
    """
    G = np.dot(X, X.T)
    S = np.sum(X**2, axis=1)
    D_squared = S[:, np.newaxis] + S[np.newaxis, :] - 2 * G
    D_squared_stable = np.maximum(0, D_squared)
    D = np.sqrt(D_squared_stable)
    return D

def calculate_distance_scipy(X: np.ndarray) -> np.ndarray:
    from scipy.spatial.distance import cdist
    return cdist(X, X)

def time_distance_methods():
    X = np.random.rand(1000, 3)
    print("List comprehension:", timeit.timeit(lambda: calculate_dist_list_comp(X), number=10))
    print("Broadcasting:", timeit.timeit(lambda: calculate_dist_broadcasting(X), number=10))
    print("Quadratic expansion:", timeit.timeit(lambda: calculate_distance_quadratic_expansion(X), number=10))
    print("Scipy cdist:", timeit.timeit(lambda: calculate_distance_scipy(X), number=10))

    """
    List comprehension: 11.344838000019081
    Broadcasting: 0.1237987499916926
    Quadratic expansion: 0.02022716694045812
    Scipy cdist: 0.17187133396510035
    """

dist = calculate_distance_quadratic_expansion(coords)

# point_idx, group_idx
groups = np.zeros(len(coords), dtype=int)

# find the 1000 shortest distances in the dist array

# indices for upper triangle (k=1 excludes diagonal)
i, j = np.triu_indices(len(coords), k=1)

# sort the distances and get the indices
flat_tri_dists = dist[i, j] # upper triangle distances flattened
sorted_indices = np.argsort(flat_tri_dists) # sort flattened array

sorted_i = i[sorted_indices]
sorted_j = j[sorted_indices]
sorted_dist = flat_tri_dists[sorted_indices]

mapping = np.column_stack((sorted_i, sorted_j, sorted_dist))
firstC = mapping[:C, :]
print(mapping)
print(firstC.shape)

class Sets:
    def __init__(self, points: np.ndarray) -> None:
        self.points = points
        self.groups = np.arange(len(points))

    def union(self, p1_idx: int, p2_idx: int) -> None:
        group1 = self.groups[p1_idx]
        group2 = self.groups[p2_idx]
        if group1 != group2: # check is technicaly redundant
            self.groups[self.groups == group2] = group1

    def group_sizes_descending(self) -> np.ndarray:
        unique, count = np.unique(self.groups, return_counts=True)
        return np.sort(count)[::-1]
    
    def is_one_group(self) -> bool:
        return len(np.unique(self.groups)) == 1



def part1():
    state = Sets(coords)
    for i, j, _ in firstC:
        state.union(int(i), int(j))
    print(state.group_sizes_descending()[:3])
    print("multiplied top 3 =",  state.group_sizes_descending()[:3].prod())

part1()

def part2():
    state = Sets(coords)
    for connection in mapping:
        i, j, _ = connection
        state.union(int(i), int(j))
        if state.is_one_group():
            break

    print(coords[int(i)][0], coords[int(j)][0])
    print(coords[int(i)][0]*coords[int(j)][0])

part2()
