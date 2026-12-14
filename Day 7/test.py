import re
from operator import add


file = open(r"C:\Users\Zephyr\Desktop\Advent 2026\Day 7\input.txt", "r")
content = file.read()
file.close()

# 1 - Extract data from input file
## Example format instructions
## G is +0,-0 from H            --> {code_0} 'is' {coords} 'from' {code_1}
## SHOVEL is between F and C    --> {code_0} 'is between' {code_1} and {code_2}
## F is at 9960,13817           --> {code_0} 'is at' {coords}
### NOTE: 'coords' are format {+-}*x,{+-}*y 

# With the regex '(\w+) is(?: (between|at))? (\S+)(?: (?:from|and) (\w+))?'

# Capture group 1: {code}
# Capture group 2: switch statement to decide instruction
# Capture group 3: {code_1} (string if instruction == between, else coords)
# Capture group 4: {code_2} (string)

# To parse coords I use the regex '([+-]?\d+),([+-]?\d+)'
# Capture group 1: num1 (string)
# Capture group 2: num2 (string)

# Save into dict:
# key: {code}(str) | value: {instruction}(Instruction)
# {coords}([int, int]) 

# InstructionTypes
class InstrType:
    INSTR_COORDS = 0
    INSTR_RELATIVE = 1
    INSTR_BETWEEN = 2

class Instruction:
    def __init__(self, instr_type, value1, value2=None):
        self.type = instr_type
        self.value1 = value1
        self.value2 = value2

    def __str__(self):
        return f"Instr({self.type}, {self.value1}, {self.value2})"

def parse_coords(line):
    nums_match = re.match("([+-]?\\d+),([+-]?\\d+)", line)
    return [int(nums_match.group(1)),int(nums_match.group(2))]

instructions_set = {}

for line in content.splitlines():
    instr_match = re.match("(\\w+) is(?: (between|at))? (\\S+)(?: (?:from|and) (\\w+))?", line)
    instr_code = instr_match.group(1)
    instr_type = instr_match.group(2)
    instr_val1 = instr_match.group(3)
    instr_val2 = instr_match.group(4)

    # Cast parsed values into correct data types (str, int, [int, int])
    match instr_type:
        case "at":
            instr_type = InstrType.INSTR_COORDS
            instr_val1 = parse_coords(instr_val1)
        case "between":
            instr_type = InstrType.INSTR_BETWEEN
        case None:
            instr_type = InstrType.INSTR_RELATIVE
            instr_val1 = parse_coords(instr_val1)
    
    instructions_set[instr_code] = Instruction(instr_type, instr_val1, instr_val2)

# Print all instructions
# for code, instr in instructions_set.items(): print(f"{' '*(6-len(code))}{code} --> {instr}")

def add_coords(c1, c2):
    return list(map(add, c1, c2))

instructions_checked = 0

# Recursive search
def retrieve_coords_from_instruction(instruction_code):
    global instructions_checked

    instr = instructions_set[instruction_code]
    instructions_checked += 1
    print(f"Searching on {instruction_code}")

    match instr.type:
        case InstrType.INSTR_COORDS:
            return instr.value1
        case InstrType.INSTR_RELATIVE:
            relative_dir = instr.value1
            relative_coords = retrieve_coords_from_instruction(instr.value2)
            return add_coords(relative_dir, relative_coords)
        case InstrType.INSTR_BETWEEN:
            relative1_coords = retrieve_coords_from_instruction(instr.value1)
            relative2_coords = retrieve_coords_from_instruction(instr.value2)
            # return [(c1+c2)/2 for c1, c2 in zip(relative1_coords, relative2_coords)]
            return [int((c1+c2)/2) for c1, c2 in zip(relative1_coords, relative2_coords)]

    return None # In case of error

solution_coords = retrieve_coords_from_instruction("SHOVEL")

# Print Solution:
print(f"SHOVEL is located at {solution_coords} after following {instructions_checked} instructions...")

# Solution: [18360, 14915]