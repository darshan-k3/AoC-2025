
from typing import Tuple

# store grid
grid = []
with open('../input.txt') as file:
    for line in file.readlines():
        line_chars = []
        for ch in line:
            if ch != '\n':
                line_chars.append(ch)
    
        grid.append(line_chars)
print(grid)

"""
function def: current position, splits (grid is global)

initial pass: (starting_pos, 0)

recursive step: for current pos
    try (x, y + 1)
    if split, run fn on left and right pos

base case: if ycoord >= len(grid) break
"""


# find starting_pos
start_pos = 0
for i, char in enumerate(grid[0]):
    if char == 'S':
        y_start = i

splits = 0
seen = set((0, y_start))
def splitter(x: int, y: int):
    global splits
    print('running!')
    print(x, y)
    print(len(grid), len(grid[0]))
    if not(0 <= x < len(grid[0])) or not(0 <= y < len(grid)):
        return 
    if not(0 <= y + 1 < len(grid)):
        return 
    if (x + 1, y) in seen:
        return 
    next_char = grid[x + 1][y]
    seen.add((x + 1, y))
    print(next_char)
    if next_char == '^':
        splitter(x, y - 1)
        splitter(x, y + 1)
        splits += 1
    else:
        next_char = '|'
        splitter(x + 1, y)

splitter(0, y_start)

print(splits)