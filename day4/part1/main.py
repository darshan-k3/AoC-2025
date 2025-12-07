
if __name__ == '__main__':
    
    with open('../input.txt') as file:
        grid = []
        for line in file.readlines():
            a = []
            for char in line:
                if char != '\n':
                    a.append(char)
            grid.append(a)
    
    print(len(grid))
    print(len(grid[0]))

    directions = [(0, -1), (0, 1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    ans = 0
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            roll_paper_count = 0
            if grid[x][y] == '@':
                for dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    print(nx, ny)
                    if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == '@':
                        roll_paper_count += 1
                
                ans += 1 if roll_paper_count < 4 else 0
    
    print(f'Answer: {ans}')

