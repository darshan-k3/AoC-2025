import re
from functools import reduce
import operator
if __name__ == '__main__':
    # 4 numbers in each worksheet, creating 4 separate arrays
    
    NUMBERS_IN_EACH_WORKSHEET = 4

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
        
        lst = map(int, numbers_in_worksheet)

        total += reduce(ops[operators[i]], lst)


    print(total)