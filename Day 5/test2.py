
# Numbers up to 4 digits, operations that go higher are discarded.
# Input operations:
# [6] [oct] [*5] [0->3] [1->9] [*9] [bksp] [/2] [9]

from collections import deque

##################################################
##################################################
##################################################

# Data type parsing/casting
def intLst_to_int(intLst:[int]) -> int:
    return int(''.join([str(x) for x in intLst]))

def int_to_intLst(num) -> [int]:
    return [int(numChar) for numChar in list(str(num))]

##################################################
##################################################
##################################################

# Button operations
def op_insert(display:int, value:int) -> int:
    display = int_to_intLst(display)
    if len(display) > 1:
        display.append(value)
    else:
        if display[0] == 0:
            display[0] = value
        else: display.append(value)

    return intLst_to_int(display)

def op_remove(display:int) -> int:
    display = str(display)
    if len(display) == 1:
        return 0
    return int(display[:-1])

def op_mult(display: int, value: int) -> int:
    return display * value

def op_divInteger(display: int, value: int) -> int:
    return int(display/value)

def op_replace(display: int, replace_target: int, replace_value: int) -> int:
    display = str(display)
    display = display.replace(str(replace_target), str(replace_value))
    return int(display)

def op_toOctal(display: int):
    return int(oct(display)[2:])

##################################################
##################################################
##################################################

# Available buttons:
# [6] [oct] [*5] [0->3] [1->9] [*9] [bksp] [/2] [9]
def button_insert6(display):
    return op_insert(display, 6)

def button_insert9(display):
    return op_insert(display, 9)

def button_remove(display):
    return op_remove(display)

def button_mul5(display):
    return op_mult(display, 5)

def button_mul9(display):
    return op_mult(display, 9)

def button_div2(display):
    return op_divInteger(display, 2)

def button_replace0_3(display):
    return op_replace(display, 0, 3)

def button_replace1_9(display):
    return op_replace(display, 1, 9)

def button_oct(display):
    return op_toOctal(display)

##################################################
##################################################
##################################################

# Main code
# Get every number possible with at most 3 button presses starting from 0

# Available buttons:
# [6] [oct] [*5] [0->3] [1->9] [*9] [bksp] [/2] [9]
buttons = [
    button_insert6, 
    button_insert9, 
    button_remove, 
    button_mul5, 
    button_mul9,
    button_div2,
    button_replace0_3,
    button_replace1_9,
    button_oct
]

# Greedy search, lets see how expensive it is
# New Note: DFS triggers too deep recursions, try BFS instead

# Adds found numbers to global dict
# Returns >= 0 if new number found
# Returns -1 if not a new number or overflow 
def press_button(current_display, button) -> int:
    new_display = button(current_display)

    # Check if button should be considered or skipped
    if len(str(new_display)) > 4:
        return -1    

    # Also skip if number has already been found 
    if numbers_found.get(new_display) != None:
        return -1 

    # Save new solution with button names
    new_button_presses = list(numbers_found[current_display])
    new_button_presses.append(button.__name__)
    numbers_found[new_display] = new_button_presses

    return new_display
 

# Start recursive search
# key: achievable display number | value: list of button presses required
numbers_found = {0: []}

displays_queue = deque()
displays_queue.append(0)

# Press all buttons recursively (breadth) over newly found values, stored in the display queue
# With this solution im not finding the pattern of buttons, but only the amount of button presses required.
while len(displays_queue) > 0:
    current_display = displays_queue.popleft()
    
    for button in buttons:
        new_display = press_button(current_display, button)
        if new_display > 0:
            displays_queue.append(new_display)

# Print Solution
print(f"Num Found | # Presses | Sequence")
for num_found, buttons_to_reach_it in sorted(numbers_found.items()):
    print(f"{num_found:6.0f} | {len(buttons_to_reach_it) :2.0f} | {buttons_to_reach_it}")

print(f"\nThe sum of all the achievable digits is {sum(list(numbers_found.keys()))}")

# Out of curiosity...
numbers_not_found = []
for i in range(10000):
    if numbers_found.get(i) == None:
        numbers_not_found.append(i)

print(f"There are {len(numbers_not_found)} numbers that can't be achieved with these buttons: ", numbers_not_found)