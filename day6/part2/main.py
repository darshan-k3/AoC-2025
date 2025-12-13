import re
from functools import reduce
import operator
"""
Version where spacing between numbers doesn't matter
"""
if __name__ == '__main__':
    # 4 numbers in each worksheet, creating 4 separate arrays
    
    NUMBERS_IN_EACH_WORKSHEET = 3

    number_lists = []

    with open('../input.txt') as file:
        for _ in range(NUMBERS_IN_EACH_WORKSHEET):
            line = file.readline()
            processed_list = re.split("\s+", line.strip())
            number_lists.append(processed_list)
    
        operator_unprocessed = file.readline()
        operators = re.split("\s+", operator_unprocessed.strip())
    
    # only two necessary (from obs)
    ops = {'+': operator.add, '*': operator.mul }

    total = 0

    for i, numbers_in_worksheet in enumerate(zip(*number_lists)):

        # find longest number
        max_length = 0
        for num in numbers_in_worksheet:
            max_length = max(max_length, len(num))

        rtl_numbers = []
        iteration = 0
        while iteration != max_length:
            current_num = ""
            for num in numbers_in_worksheet:
                if 0 <= len(num) - 1 - iteration < len(num):
                    current_num += num[len(num) - 1 - iteration]
            print(f'On iteration {iteration} from {numbers_in_worksheet} I get {current_num} back ')
            rtl_numbers.append(int(current_num))
            iteration += 1
        
        total += reduce(ops[operators[i]], rtl_numbers)
        print(f'{numbers_in_worksheet} with operator {operators[i]} resulted in a result of {reduce(ops[operators[i]], rtl_numbers)}')
        

    
    print(total)

        