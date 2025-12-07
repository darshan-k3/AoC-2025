


def repeatingNum(num: str) -> bool:
    for repeated_length in range(1, (len(num) // 2) + 1):
        if len(num) % repeated_length == 0:
            if num[0:repeated_length] * (len(num) // repeated_length) == num:
                return True
    return False

if __name__ == '__main__':
    totalInvalidIds = 0
    with open('../input.txt', 'r') as file:
        for line in file.readlines():
            ranges = line.split(",")
            # using range overwrites namespace range ...
            for rnge in ranges:
                start, end = rnge.split("-")
                for num in range(int(start), int(end) + 1):
                    if repeatingNum(str(num)):
                        print(f'Repeating num found: {num}')
                        totalInvalidIds += num
    print(f'Answer: {totalInvalidIds}')


