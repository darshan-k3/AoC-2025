
# Brute force - find all possible 2 digit combs in string, maintain max, sum total
if __name__ == '__main__':
    total_joltage = 0
    with open('../input.txt') as file:
        for battery in file.readlines():
            current_maximal_joltage = 0
            for i in range(len(battery)):
                for j in range(i + 1, len(battery)):
                    current_maximal_joltage = max(current_maximal_joltage, int(battery[i] + battery[j]))
            print(f'For battery {battery}, maximal joltage is: {current_maximal_joltage}')
            total_joltage += current_maximal_joltage
    
    print(f'Answer: {total_joltage}')