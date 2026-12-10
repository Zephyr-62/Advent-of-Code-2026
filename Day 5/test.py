
# Input operations:
# [6] [oct] [*5] [0->3] [1->9] [*9] [bksp] [/2] [9]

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

#Greedy search, lets see how expensive it is:
numbers_found = {0: []}

for button1 in buttons:
    number_button1 = button1(0)
    num_exists = numbers_found.get(number_button1)
    if not num_exists or len(num_exists) > 1:
        numbers_found[number_button1] = [button1.__name__]

    for button2 in buttons:
        number_button2 = button2(number_button1)
        num_exists = numbers_found.get(number_button2)
        if not num_exists or len(num_exists) > 2:
            numbers_found[number_button2] = [button1.__name__, button2.__name__]

        for button3 in buttons:
            number_button3 = button3(number_button2)
            num_exists = numbers_found.get(number_button3)
            if not num_exists:
                numbers_found[number_button3] = [button1.__name__, button2.__name__, button3.__name__]

# Print Solution
for num_found, buttons_to_reach_it in sorted(numbers_found.items()):
    print(f"{num_found:6.0f} | {buttons_to_reach_it}")

print(f"\nThe sum of all the achievable digits is {sum(list(numbers_found.keys()))}")
