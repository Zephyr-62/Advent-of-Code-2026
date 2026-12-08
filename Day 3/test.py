file = open(r"C:\Users\Zephyr\Desktop\Advent of Code 2026\Day 3\input2.txt", "r")
content = file.read()
file.close()

lines = content.splitlines()
line_size = len(lines[0])

tree_count = 0



for lineIdx in range(len(lines)):
    line = lines[lineIdx]

    # Find first two trees in row
    # find first tree in row
    firstCornerIdx = line.find('#')
    if firstCornerIdx == -1:
        continue
    
    secondCornerIdx = firstCornerIdx

    while True:
        # find next tree in row
        secondCornerIdx = line.find('#', secondCornerIdx + 1)
        
        # if no more trees after second corner, then skip first corner to the next tree and continue
        if secondCornerIdx == -1:           
            firstCornerIdx = line.find('#', firstCornerIdx + 1)
            if firstCornerIdx == -1:
                break

            secondCornerIdx = firstCornerIdx
            continue    

        # verify if square exists below with side firstCornerIdx and secondCornerIdx as corners
        squareSide = secondCornerIdx - firstCornerIdx

        if lineIdx + squareSide >= len(lines):
            continue

        row_below = lines[lineIdx + squareSide]
        if row_below[firstCornerIdx] == '#' and row_below[secondCornerIdx] == '#':
            tree_count += 1
            print(f"Square size: {squareSide} | rows({lineIdx}, {lineIdx + squareSide}) | columns ({firstCornerIdx}, {secondCornerIdx})")

        

print(tree_count)


