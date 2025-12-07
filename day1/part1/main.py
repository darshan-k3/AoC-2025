
if __name__ == "__main__":
    # num of times dial is left pointing at 0
    ans = 0
    pos = 50
    sign = lambda dir: 1 if dir == 'R' else -1
    with open('../input.txt', 'r') as file:
        for line in file.readlines():
            dir, num = line[0], int(line[1:])
            pos = ((sign(dir) * num) + pos) % 100
            if pos == 0:
                ans += 1
    print(f'Answer: {ans}')