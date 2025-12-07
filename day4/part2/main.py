
if __name__ == '__main__':
    
    with open('../input.txt') as file:
        grid = []
        for line in file.readlines():
            a = []
            for char in line:
                if char != '\n':
                    a.append(char)
            grid.append(a)

    directions = [(0, -1), (0, 1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    can_continue = True
    indices_to_remove = []
    total_removed = 0
    while can_continue:
        ans = 0
        for x in range(len(grid)):
            for y in range(len(grid[0])):
                roll_paper_count = 0
                if grid[x][y] == '@':
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == '@':
                            roll_paper_count += 1
                    
                    # ans += 1 if roll_paper_count < 4 else 0
                    if roll_paper_count < 4:
                        ans += 1
                        indices_to_remove.append([x, y])
        
        for x, y in indices_to_remove:
            grid[x][y] = '.'
        
        total_removed += ans
        print(f'Removed: {ans} in this iteration')
        print(f'Total removed so far: {total_removed}')

        if ans == 0:
            can_continue = False

    print(f'Answer: {total_removed}')

