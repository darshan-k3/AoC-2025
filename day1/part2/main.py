import math
if __name__ == "__main__":
    # num of times any click causes the dial to point at 0
    ans = 0
    pos = 50
    sign = lambda dir: 1 if dir == 'R' else -1
    with open('../input.txt') as file:
        for line in file.readlines():
            print(f'Line: {line}')
            dir, num = line[0], int(line[1:])
            final_pos = (sign(dir) * num + pos)
            # case 1
            if pos != 0 and final_pos > 100:
                # print(f'Positive click through 0 found: {distance}', end="\t")
                ans += final_pos // 100
                
            # case 2
            if pos != 0 and final_pos < 0:
                # print(f'Negative click through 0 found: {distance}', end="\t")
                ans += abs(final_pos // 100)

            if pos == 0:
                print(f'Exact 0 click found: {pos}', end="\t")
                print(f'Distance at 0 clicks: {final_pos}', end = "\t")    
                ans += 1
            pos = final_pos % 100
            print(f'New ans is: {ans}')
    print(f'Answer: {ans}')