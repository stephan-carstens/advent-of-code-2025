from pprint import pprint

# with open('data/aoc25_day7_example.txt') as f:
with open('data/aoc25_day7_input.txt') as f:
    lines = f.read().splitlines()

data = [[c for c in line] for line in lines] # 2d array of chars (r, c)
pprint(data)

# state = total splits; (prev row, current row), and todo rows
n_rows = len(data)
n_cols = len(data[0])
n_splits_accumulated = 0

for i in range(1, n_rows): 
    prev_row = data[i-1]
    curr_row = data[i]

    for j in range(n_cols):
        if prev_row[j] not in ('|', 'S'):  # column in previous row doesn't have beam
            continue

        if curr_row[j] != '^': 
            curr_row[j] = '|'
            continue
        
        # current row has splitter        
        if j>0 and curr_row[j-1] != '^': curr_row[j-1] = "|" 
        if j<n_cols-1 and curr_row[j+1] != '^': curr_row[j+1] = "|"
        n_splits_accumulated += 1 # assume splitter are not adjacent

    data[i] = curr_row

    print(f"Step {i}: splits: {n_splits_accumulated}")

print(f"Total splits: {n_splits_accumulated}")