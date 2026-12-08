

file = open("input.txt", "r")
content = file.read()
file.close()

nums_map = {}

for line in content.splitlines():
    nums_map[line] = nums_map.get(line, 0) + 1

# get the keys sorted based on their values
keys_sorted = sorted(nums_map.keys(), key=lambda x: nums_map[x])

# multiplicative aggregate
aggregate = 1
for i in range(3):
    print(f"{keys_sorted[i]}: {nums_map[keys_sorted[i]]}")
    aggregate *= int(keys_sorted[i])

print(aggregate)

