import math
if __name__ == "__main__":
    # num of times any click causes the dial to point at 0
    ans = 0
    pos = 50
    sign = lambda dir: 1 if dir == 'R' else -1
    with open('../input.txt') as file:
        for line in file.readlines():
            dir, num = line[0], int(line[1:])
            for i in range(num):
                pos = (pos + sign(dir)) % 100
                if pos == 0:
                    ans += 1
            

    print(f'Answer: {ans}')