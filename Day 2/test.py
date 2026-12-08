file = open("input.txt", "r")
content = file.read()
file.close()

# roygbv: Order of operations
color_idx ={ 'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
sorting_idx ={ 'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}

print(content)
print("#"*30)
content = list(content)
content.pop(0)

content = sorted(content, key=lambda x: sorting_idx[x])

content.insert(0, 'r')
print(content)


current_idx = 0
n_steps = 0

for char in content:
    new_idx = color_idx[char]

    if current_idx < new_idx:
        n_steps += new_idx - current_idx
        current_idx = new_idx
    else:
        n_steps += 6 - (current_idx - new_idx)
        current_idx = new_idx

print(n_steps)