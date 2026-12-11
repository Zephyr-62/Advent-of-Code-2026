
import re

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
            solution_string += f"{n:4.0f} - "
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


# 3 - Weave adjacent lines, top to bottom, until center is reached
center_coord = int(len(solution_grid)/2) # Implicit floor e.g. size 5 gives center idx 2
solution_number = -1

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

    column_idx = solution_idx[top_right_number][0] + 1
    is_solution_column = column_idx == center_coord

    solution_grid[0].append(current_number)
    solution_idx[current_number] = [column_idx, 0]  

    row_idx = 0
    # Iterate through numbers down the column until end reached
    while True:
        # Check if this is the center coord
        if row_idx == center_coord and is_solution_column:
            solution_number = current_number
            break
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
    
    if solution_number != -1:
        break

# 4 - Print solution

print(f"Side length: {len(solution_grid)}") 
print(f"Number at the center of the square grid: {solution_number}")


