from collections import defaultdict, deque

if __name__ == '__main__':
    total_joltage = 0
    with open('../input.txt') as file:
        for battery in file.readlines():
            d = defaultdict(deque)
            index = 0
            for digit in battery[:-1]:
                d[int(digit)].append(index)
                index += 1
            
            numbers_to_choose = 12
            indices_chosen = []
            for i in range(9, 0, -1):
                while len(d[i]) != 0 and numbers_to_choose > 0:
                    indices_chosen.append(d[i].popleft())
                    numbers_to_choose -= 1

            final_number = ""

            # now you have a list of indices of numbers to choose from
            for i in sorted(indices_chosen):
                final_number += battery[i]
            
            print(f'Final number: {final_number}')

            total_joltage += int(final_number)
        
    print(f'Answer: {total_joltage}')
