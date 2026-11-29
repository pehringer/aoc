#include <stdio.h>
#include <string.h>

#define BUFFER_SIZE 16384

int toggle_(int x) {
	return x + 2;
}

int turn_on_(int x) {
	return x + 1;
}

int turn_off_(int x) {
	return x > 0 ? x - 1 : 0;
}

int main(void) {
	FILE *file = fopen("PuzzleInput.txt", "r");
	if(file == NULL) {
		perror("error opening PuzzleInput.txt");
		return 0;
	}
	char input[BUFFER_SIZE];
	size_t size = fread(input, sizeof input[0], BUFFER_SIZE, file);
	fclose(file);
	if(size == BUFFER_SIZE) {
		printf("error reading PuzzleInput.txt: BUFFER_SIZE too small\n");
		return 0;
	}

	char grid[1000][1000], operation[10];
	int index = 0, rowStart, columnStart, rowStop, columnStop, chars;
	while(sscanf(input+index, "%99[^0123456789]%d,%d through %d,%d\n%n", operation, &rowStart, &columnStart, &rowStop, &columnStop, &chars) == 5) {
		index += chars;
		int (*function)(int);
		if(strcmp(operation, "toggle ") == 0) {
			function = toggle_;
		} else if(strcmp(operation, "turn on ") == 0) {
			function = turn_on_;
		} else if(strcmp(operation, "turn off ") == 0) {
			function = turn_off_;
		}
		for(int row = rowStart; row <= rowStop; row++) {
			for(int column = columnStart; column <= columnStop; column++) {
				grid[row][column] = function(grid[row][column]);
			}
		}
	}
	int lit = 0;
	for(int row = 0; row < 1000; row++) {
		for(int column = 0; column < 1000; column++) {
			lit += grid[row][column];
		}
	}

	printf("Answer: %d\n", lit);
	return 0;
}
