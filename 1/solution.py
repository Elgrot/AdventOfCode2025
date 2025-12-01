# https://adventofcode.com/2025/day/1
def read_input(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]
    

starting_position = 50
pointing_zero = 0
for rotation in read_input('AdventOfCode2025/1/input.txt'):
    if rotation[0] == 'L':
        starting_position -= int(rotation[1:])
    elif rotation[0] == 'R':
        starting_position += int(rotation[1:])
    starting_position %= 100
    if starting_position == 0:
        pointing_zero += 1

print(f"Final position: {starting_position}")
print(f"Number of times pointing to zero: {pointing_zero}")