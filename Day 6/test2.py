
import re
import time
from operator import add, sub

file = open(r"C:\Users\Zephyr\Desktop\Advent 2026\Day 6\input.txt", "r")
content = file.read()
file.close()


# My process will consist of the following concept.
# 1. First find the connections of every number and store it in a dict to have a
# more clear representation of the data
# 2. Then find one edge of the shape. Start with one corner (it only has two connections), 
# and continue "sewing" numbers in one direction along the edge of the grid until
# another corner is found. To do so, seek how many connections each connected number has,
# and select those with 3. Stop when a number with 2 connections is found.
# 3. Now follow along the edge I created starting from the connection of the corner.
# Store the number you come from and continue with the other. To ensure I continue along
# the edge I will check if the number Im selecting as a next step has a connection to a
# number already stored in the solution (that is not the one number I'm coming from)


# Legend: '*' Current number | 'x' Found number | '.' Number not located
# 1. Create first edge
# *.... # x*... # xx*.. # xxx*. # xxxx* #
# ..... # ..... # ..... # ..... # ..... #
# ..... # ..... # ..... # ..... # ..... #
# ..... # ..... # ..... # ..... # ..... #
# ..... # ..... # ..... # ..... # ..... #
# 2. Now Iterate along numbers that already have at least one successor in 
# the solution, but that is not the current number or that is not already in the solution
# xxxxx # xxxxx # xxxxx #
# ....* # ...*x # ..*xx #
# ..... # ..... # ..... #
# ..... # ..... # ..... #
# ..... # ..... # ..... #
# Note: I changed my mind and I will interpret this in columns instead of rows, and do top
# to bottom instead of snake for ease of implementation.


def print_solution_grid(grid):
    print("\033[F"*(len(grid)*2+2))
    solution_string = ""
    for row in grid:
        for n in row:
            solution_string += f"{n:4.0f}-"
        solution_string += "\n\n"
    print(solution_string)
# Call print("\n"*len(grid) + 1, end="") before loop

# Dict key: number, value: [connected numbers]
number_connections = {}

# 1 - Build number_connections dictionary 

for line in content.splitlines():
    # Parse line:
    number = int(re.findall("^(\\d+)", line)[0])
    for connection in re.findall("[-,](\\d+)", line):
        conn_number = int(connection)

        if number_connections.get(number) == None:
            number_connections[number] = []
        if number_connections.get(conn_number) == None:
            number_connections[conn_number] = []
        number_connections[number].append(conn_number)
        number_connections[conn_number].append(number) # Make sure to make connection double sided

# Find any corner
corner_num = -1
for num, conns in number_connections.items():
    if len(conns) == 2:
        corner_num = num
        break

# 2 - Weave numbers along edge
# Pick any corner connection at random, then start iterating with connections that have length 3 
# Lets interpret walk direction as column, and with that we create all arrays required to store rows
solution_grid = []
solution_grid.append([corner_num])
# Number to coords in grid
solution_idx = {}
solution_idx[corner_num] = [0,0]

# Init loop
n_connections_next = 3
n_row = 0
current_number = corner_num


while n_connections_next > 2:
    n_row += 1
    for num in number_connections[current_number]:
        if solution_idx.get(num) != None: continue
        n_connections_next = len(number_connections[num])
        if n_connections_next < 4:
            next_number = num
            break
    
    solution_grid.append([next_number])
    solution_idx[next_number] = [0, n_row]
    current_number = next_number


# 3 - Weave adjacent lines, top to bottom
grid_size = len(solution_grid)

# Escape lines to fit grid printing
print("\n"*(len(solution_grid)*2 + 1), end="")

while True:
    # Start column search
    # Get the number to the top right and get its right connection
    top_right_number = solution_grid[0][-1] 

    current_number = -1
    for num in number_connections[top_right_number]:
        if solution_idx.get(num) == None:
            current_number = num
            break

    # Triggered when last column is complete, exit loop
    if current_number == -1:
        break

    column_idx = solution_idx[top_right_number][0] + 1
    solution_grid[0].append(current_number)
    solution_idx[current_number] = [column_idx, 0]  

    row_idx = 0
    # Iterate through numbers down the column until end reached
    while True:
        next_number = -1

        for num in number_connections[current_number]:
            # Skip successors already in solution
            # This includes top and left numbers
            if solution_idx.get(num) != None: continue

            # If this possible next number has a _successor_ that is already in the
            # solution but is not the current number, select it as next step.
            # If no number is found, we reached the bottom of the column
            number_is_valid = False
            for sub_num in number_connections[num]:
                if solution_idx.get(sub_num) != None and sub_num != current_number:
                    number_is_valid = True
                    break
            
            if number_is_valid:
                next_number = num
                break        

        # End of column, no valid successors found
        if next_number == -1:
            break

        row_idx += 1
        solution_grid[row_idx].append(next_number)
        solution_idx[next_number] = [column_idx, row_idx]  
        current_number = next_number
        print_solution_grid(solution_grid)


# 4 - Print solution 1

print(f"Grid Side Length: {len(solution_grid)}")

## PART 2
# Rotate/flip the grid so that: 
# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
# What are the coords of id 2026?

# NOTE: Grid side length seems to be smaller than the requested coordinates for
#  ids 1,2, and 3, so a *TRANSLATION* is also required

solution_coords = [-1,-1]
orig_ids_coords = []
target_ids_coords = [[47,30],[29,59],[56,35]]

# Points defined in 2D
def two_points_vector(fromPoint, toPoint):
    return [dest - orig for orig, dest in zip(fromPoint, toPoint)]

# Print original orientation
for i in range(3):
    num_coords = solution_idx[i + 1]
    destination_coords = target_ids_coords[i]
    orig_ids_coords.append(num_coords)
    direction = two_points_vector(num_coords, destination_coords)
    print(f"Number {i+1} is located at {num_coords} (should be {destination_coords}, direction: {direction})")

# I need to find the formula to transform any id from one orientation into the correct one
# (I am assuming that posisible transformations are flips, 90º rotations, and integer translations)
# To do so, I need to calculate this new orientation from the Points A,B, and C (ids 1,2,3, respectively)
# So I have to compare A->B to A'->B' and A->C to A'->C', which gives me U, U', V, and V'
# With these I have to figure out which axis to flip (if any), and if I should swap coords x and y,
#  and finally extract the translation between any pair of homonimous points e.g. A->A'
# So the formula would consist of:  (*-1 required axes, swap coords if required, and finally add translation)

# Define all points and their triangle edge vectors
A1 = orig_ids_coords[0]
B1 = orig_ids_coords[1]
C1 = orig_ids_coords[2]

A2 = target_ids_coords[0]
B2 = target_ids_coords[1]
C2 = target_ids_coords[2]

U1 = two_points_vector(A1,B1)
V1 = two_points_vector(A1,C1)

U2 = two_points_vector(A2,B2)
V2 = two_points_vector(A2,C2)

print("U:", U1, "V:", V1)
print("U':", U2, "V':", V2)

apply_coord_switch = abs(U1[0]) == abs(U2[1]) and abs(U1[1]) == abs(U2[0]) and \
    abs(V1[0]) == abs(V2[1]) and abs(V1[1]) == abs(V2[0])

flip_idx = 1 if apply_coord_switch else 0
apply_flip_x = U1[0] > 0 and U2[flip_idx] < 0 or \
                U1[0] < 0 and U2[flip_idx] > 0

flip_idx = 0 if apply_coord_switch else 1
apply_flip_y = U1[1] > 0 and U2[flip_idx] < 0 or \
                U1[1] < 0 and U2[flip_idx] > 0

translation = [0,0]
def apply_transformation(point):
    if apply_coord_switch:
        point = [point[1], point[0]]
    
    if apply_flip_x: point[0] *= -1
    if apply_flip_y: point[1] *= -1

    return list(map(add, point, translation ))


translation = list(map(sub, A2, apply_transformation(A1)))

print("# Transformations required")
print(f"- Swap coords: {apply_coord_switch}")
print(f"- Flip X sign: {apply_flip_x}")
print(f"- Flip Y sign: {apply_flip_y}")
print(f"- Translation: {translation}")

# Print solution 2:

original_2026_coords = solution_idx[2026]
print(f"Number 2026 originally located at {original_2026_coords} is now located at {apply_transformation(original_2026_coords)}")

print("Original reference numbers:")
print(f"Id 1: original coords {A1} | transformed {apply_transformation(A1)} | expected {A2}")
print(f"Id 2: original coords {B1} | transformed {apply_transformation(B1)} | expected {B2}")
print(f"Id 3: original coords {C1} | transformed {apply_transformation(C1)} | expected {C2}")