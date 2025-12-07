if __name__ == '__main__':
    ranges = []
    with open('../input.txt') as file:
        content = file.read()
        unprocessed_ranges, ids = content.split("\n\n")
    
    for line in unprocessed_ranges.splitlines():
        start, end = line.split("-")
        ranges.append([int(start), int(end)])

ranges.sort()

merged_ids = []

for rnge in ranges:
    if not merged_ids or merged_ids[-1][1] < rnge[0]:
        merged_ids.append(rnge)
    else:
        merged_ids[-1][1] = max(merged_ids[-1][1], rnge[1])

total_fresh = 0 
for start, end in merged_ids:
    total_fresh += end - start + 1

print(f'Answer: {total_fresh}')
