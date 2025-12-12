import numpy as np
from src.parsing import readlines

# lines = readlines("data/aoc25_day9_example.txt")
lines = readlines("data/aoc25_day9_input.txt")
coords = np.array([[int(item) for item in line.split(",")] for line in lines])

def calculate_dist_broadcasting(X):
    diff = X[:, np.newaxis, :] - X[np.newaxis, :, :] 
    return abs(diff)+1

dist = calculate_dist_broadcasting(coords)
print(dist)
print(dist.shape)
area = dist.prod(axis=2)
print(area)
print(np.max(area))