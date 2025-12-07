


def repeatingNum(num: str) -> bool:
    if len(num) % 2 != 0: return False
    middle = len(num) // 2
    return num[0:middle] * 2 == num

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


