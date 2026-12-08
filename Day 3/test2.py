import math

file = open(r"C:\Users\Zephyr\Desktop\Advent of Code 2026\Day 3\input.txt", "r")
content = file.read()
file.close()

lines = content.splitlines()
line_size = len(lines[0])

squares_count = 0

### Process
# Given a position, calculate all the squares equal or below its height:
# Select each vertex, then use every other preceeding vertex to calculate the other two vertices.
# If all four vertices are trees, then increment squares_count

### Square defined as four vertices, A, B, C, D
###    in an 'S' formation with A always on top
###     ---------------------------------
###  . . A .  ###  . A . .  ###  A . . C  ###
###  B . . .  ###  . . . C  ###  . . . .  ###
###  . . . C  ###  B . . .  ###  . . . .  ###
###  . D . .  ###  . . D .  ###  B . . D  ###

# A is a pivot. B slides through every position below (row-major), 'rotating' 
# the possible square counter-clockwise

### How to calculate each vertex given the first two:
# P = xPos, yPos
# A = x_A, y_A
# B = x_B, y_B
# C = x_A + |y_B - y_A|, yA + |x_B - x_A| ==> Store in x_AbsDiff and y_AbsDiff to avoid repeating calculations
# D = x_B + |y_B - y_A|, yB + |x_B - x_A|

### Vertex out of bounds when:
# P.x < 0 or P.x >= line_size # Can't happen to B, only (C || C&&D)
# P.y >= len(lines)           # Can't happen to any vertex alone except D
# Early B Skips (from more to less common?):
# 'C exits bounds horizontally' ==> if y_AbsDiff + x_A >= len(line)
# 'D exits bounds vertically'   ==> If x_AbsDiff + y_B >= len(lines) ==> square would be out of bounds vertically; 

### Avoid extra count of squares:
## when rotated 90º:
# Skip if x_A == x_B
## When corner C is higher than B:
# Skip if x_B >= x_A & y_B > y_A
### Which can be reduced to:
# With _always_ y_B > y_A ==> Skip if x_B > x_A; 
# This counts AABB only when A and B are on the same column, and only to the right side 



# Loop for every individual tree set to corner A
for lineIdx in range(len(lines) - 1): # Skip last line, since no new squares can be generated underneath
    line = lines[lineIdx]
    
    # Initialize for loop search to start at 0
    x_A = -1
    # Rename variable for clarity
    y_A = lineIdx   

    # Loop through every colum to set as corner A in current line
    while True:
        # Find first tree in current row
        x_A = line.find('#', x_A + 1)
        if x_A == -1:
            break
        
        # Set second at the beginning of next row to initialize loop search
        x_B = -1
        y_B = y_A + 1

        # Loop to find every tree after A, set it to B and calculate if square exists
        while True:

            # Reached bottom forest with B, skip to next A
            if y_B >= len(lines):
                break

            # Find next B tree in current row
            x_B = lines[y_B].find('#', x_B + 1)
            
            # No more trees left in row for corner B, skip to next row
            if x_B == -1:
                y_B += 1
                continue

            # If B is ahead of C, it would double count squares, skip to next row
            if x_B > x_A:
                x_B = -1
                y_B += 1
                continue

            b_line = lines[y_B]

            # Calculate abs differences and early skip if possible out of bounds coord
            y_AbsDiff = abs(y_B - y_A)
            # 'C exits bounds horizontally'
            if y_AbsDiff + x_A >= len(b_line): continue

            x_AbsDiff = abs(x_B - x_A)
            # 'D exits bounds vertically'
            if x_AbsDiff + y_B >= len(b_line): continue

            # Calculate C and D coords
            x_C, y_C = x_A + y_AbsDiff, y_A + x_AbsDiff
            x_D, y_D = x_B + y_AbsDiff, y_B + x_AbsDiff

            # Check if C and D are trees
            if lines[y_C][x_C] == '#' and lines[y_D][x_D] == '#':
                squares_count += 1
                sqr_size = math.sqrt(pow(x_AbsDiff,2) + pow(y_AbsDiff, 2))
                print(f"Square size: {sqr_size:6.2f} ({x_AbsDiff:3.0f}, {y_AbsDiff:3.0f}) | A:({x_A:3.0f}, {y_A:3.0f}) | B:({x_B:3.0f}, {y_B:3.0f}) | C:({x_C:3.0f}, {y_C:3.0f}) | D:({x_D:3.0f}, {y_D:3.0f})")

print(squares_count)

