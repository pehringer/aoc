input = ""
with open("PuzzleInput.txt") as file:
	input = file.read()

input = input.replace("turn ", "")
input = input.replace("through ", "")
input = input.replace(",", " ")
input = input.split()

function = {
	"on":     lambda x : x + 1,
	"off":    lambda x : max(x - 1, 0),
	"toggle": lambda x : x + 2,
}

grid = [[0 for j in range(1000)] for i in range(1000)]
for i in range(0, len(input), 5):
	operation = function[input[i]]
	row_start, column_start = int(input[i+1]), int(input[i+2])
	row_stop, column_stop = int(input[i+3]), int(input[i+4])
	for row in range(row_start, row_stop+1):
		for column in range(column_start, column_stop+1):
			grid[row][column] = operation(grid[row][column])
lit = sum(sum(row) for row in grid)

print("Answer:", lit)
