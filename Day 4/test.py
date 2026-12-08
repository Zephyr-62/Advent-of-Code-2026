import re 

# Possible inputs: 'roygbv?'
# Possible outputs: 'roygbv' --> sum(len(output))


file = open(r"C:\Users\Zephyr\Desktop\Advent of Code 2026\Day 3\input.txt", "r")
content = file.read()
file.close()

barcodes_list = content.splitlines()

code_maxLen = len(barcodes_list[0])

txt = "The rain in Spain"
for x in re.finditer("i", txt):
    
    print(x.start())



