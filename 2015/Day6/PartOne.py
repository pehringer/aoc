input = ""
with open("PuzzleInput.txt") as file:
	input = file.read()

input = input.replace("turn ", "")
input = input.replace("through ", "")
input = input.replace(",", " ")
input = input.split()

def on(grid, row, column):
	grid[row][column] = 1

def off(grid, row, column):
	grid[row][column] = 0

def toggle(grid, row, column):
	grid[row][column] += 1
	grid[row][column] %= 2

grid = [[0 for j in range(1000)] for i in range(1000)]
for i in range(0, len(input), 5):
	operation = None
	match input[i]:
		case "on":
			operation = on
		case "off":
			operation = off
		case "toggle":
			operation = toggle
	row_start, column_start = int(input[i+1]), int(input[i+2])
	row_end, column_end = int(input[i+3])+1, int(input[i+4])+1
	for row in range(row_start, row_end):
		for column in range(column_start, column_end):
			operation(grid, row, column)
lit = sum(sum(row) for row in grid)

print("Answer:", lit)
