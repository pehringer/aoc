input = ""
with open("PuzzleInput.txt") as file:
	input = file.read()

input = input.split('\n');
input = [line.split() for line in input if line != ""]

def get_signal(b_override, signals, token):
	if token == "b" and b_override is not None:
		return b_override
	if token.isnumeric():
		return int(token)
	elif token in signals:
		return signals[token]
	return None

def run_input(b_override, input):
	input = input.copy()
	signals = {}
	while len(input) > 0:
		for i in range(len(input)):
			match len(input[i]):
				case 3:
					operation = "->"
					a = get_signal(b_override, signals, input[i][0])
					if a is None:
						continue
					b = input[i][2]
				case 4:
					operation = input[i][0]
					a = get_signal(b_override, signals, input[i][1])
					if a is None:
						continue
					b = input[i][3]
				case 5:
					operation = input[i][1]
					a = get_signal(b_override, signals, input[i][0])
					if a is None:
						continue
					b = get_signal(b_override, signals, input[i][2])
					if b is None:
						continue
					c = input[i][4]
			match operation:
				case "->":
					signals[b] = a
				case "NOT":
					signals[b] = a ^ 65535
				case "OR":
					signals[c] = a | b
				case "AND":
					signals[c] = a & b
				case "LSHIFT":
					signals[c] = (a << b) & 65535
				case "RSHIFT":
					signals[c] = a >> b
			input.pop(i)
			break
	return signals["a"]


a = run_input(None, input)
a = run_input(a, input)

print("Answer:", a)
