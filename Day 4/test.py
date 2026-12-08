# Possible inputs: 'roygbv?'
# Possible outputs: 'roygbv' --> sum(len(output))


file = open(r"C:\Users\Zephyr\Desktop\Advent 2026\Day 4\input.txt", "r")
content = file.read()
file.close()

barcodes_list = content.splitlines()
instr_count = 0

# Calculate # of instructions for every barcode
for barcode in barcodes_list:

    # Get number and positions of different characters in code
    existing_chars = {}
    for i in range(len(barcode)):
        char = barcode[i]
        if char != "?":
            if not existing_chars.get(char):
                existing_chars[char] = []
            existing_chars[char].append(i)

    # Lower bound instruction size is the number of different characters
    min_instr_size = len(existing_chars)

    # Skip single instruction solutions
    if min_instr_size < 2:
        instr_count += 1
        current_solution = '?' if min_instr_size == 0 else list(existing_chars.keys())[0]
        print("--", f"{barcode:8}", f"  |  {current_solution:8}  |  ")
        continue

    # Loop for every divisor until solution found
    current_divisor = min_instr_size

    while True:
        current_solution = list('?' * current_divisor)
        skip_to_next_divisor = False

        # Iterate through every char's position and increment divisor if there is a clash
        for char, char_positions in existing_chars.items():            
            for char_pos in char_positions:
                solution_idx = char_pos % current_divisor
                solution_char = current_solution[solution_idx]

                # If solution already occupied by another character there is a clash
                # Skip to next divisor
                if not solution_char == char and not solution_char == '?':
                    skip_to_next_divisor = True
                    break
                
                # Set char in free divisor position
                current_solution[solution_idx] = char 
            
            if skip_to_next_divisor:
                break

        # Solution found if not skipping
        if not skip_to_next_divisor:
            current_solution = "".join(current_solution)
            instr_count += len(current_solution)
            break

        current_divisor += 1

    print("--", f"{barcode:8}", f"  |  {current_solution:8}  |  ", existing_chars)

print(f"Number of instructions required: {instr_count}")


### My thought process ###

# To account for code patterns, each different character has to live in a position
# within the code so that they have sepparable division remainders

# e.g. "yog?o??" ==> {'y': [0], 'o': [1, 4], 'g': [2]}
# Min division is 3, because of 3 different characters
# No reminder can be repeated except for numbers within the same character (e.g. 'o')
# y = 0 | o = 1, 1 | g = 2 ==> solution, order characters based on remainder: 'yog'

# If not, increase divisor by 1 and try again
# e.g. "???r?gbo" ==>  {'r': [3], 'g': [5], 'b': [6], 'o': [7]}
# Div 4 ==> r = 3, g = 1, b = 2, o = 3 ==> clash on remainder 3, increase divisor
# Div 5 ==> r = 3, g = 0, b = 1, o = 2 ==> solution, code would be 'gbor?'m with ? being any char

# With codes where a single character might appear several times in pattern
# e.g. v?v??r? ==> {'v': [0, 2], 'r': [5]}
# Div 2 ==> v = 0, 0 | r = 1 ==> solution 'vr'

# e.g. "vbboy?o" ==> {'v': [0], 'b': [1, 2], 'o': [3, 6], 'y': [4]}
# Div 4 ==> v = 0 | b = 1, 2 | o = 3, 2 | y = 0 ==> clash on remainders 0, 2
# Div 5 ==> v = 0 | b = 1, 2 | o = 3, 1 | y = 4 ==> clash on remainder 1
# Div 6 ==> v = 0 | b = 1, 2 | o = 3, 0 | y = 4 ==> clash on remainder 0
# Div 7 ==> v = 0 | b = 1, 2 | o = 3, 6 | y = 4 ==> solution: 'vbboy?o'

# ## Observation ##
# This process seems to work fine but:
# Notice the descending pattern on the clashing reminders, is this something I can exploit?
# I could maybe try with the lowest possible divisor (# of distinct chars), and then add the highest
#  remainder + 1 as the instruction length requried. Need to prove this holds for any case 

# Another test to visualize the previous observation 
# e.g. "vbbo?yo" ==> {'v': [0], 'b': [1, 2], 'o': [3, 6], 'y': [5]}
# Div 4 ==> v = 0 | b = 1, 2 | o = 3, 2 | y = 1 ==> clash on remainders 1, 2
# Div 5 ==> v = 0 | b = 1, 2 | o = 3, 1 | y = 0 ==> clash on remainder 0, 1
# Div 6 ==> v = 0 | b = 1, 2 | o = 3, 0 | y = 5 ==> clash on remainder 0
# Div 7 ==> v = 0 | b = 1, 2 | o = 3, 6 | y = 5 ==> solution: 'vbboy?o'

# Example crafted to be malicious against observation
# 'abc?cabcb' ==> a:[0,5], b:[1,6,8], c:[2,4,7]
# Div 3 ==> a = 0, 2 | b = 1, 0, 2 | c = 2, 1, 1 ==> clash on 0, 1, 2
# Div 4 ==> a = 0, 1 | b = 1, 2, 0 | c = 2, 0, 3 ==> clash on 0, 1, 2
# Div 5 ==> a = 0, 0 | b = 1, 1, 3 | c = 2, 4, 2 ==> solution: 'abcbc'
# So the observation did not seem as straightforward now...
# I will implement the basic process now, having this on the back of my mind for the second 
# part of the problem