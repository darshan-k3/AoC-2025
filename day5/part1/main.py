
if __name__ == '__main__':
    ranges = []
    with open('../input.txt') as file:
        content = file.read()
        unprocessed_ranges, ids = content.split("\n\n")
    
    for line in unprocessed_ranges.splitlines():
        start, end = line.split("-")
        ranges.append((int(start), int(end)))
    
    ranges.sort()

    ans = 0
    for id in ids.splitlines():
        found = False
        for start, end in ranges:
            if start <= int(id) <= end:
                print(f'ID found: {id}')
                found = True
                break

        if found:
            ans += 1
    
    print(f'Answer: {ans}')