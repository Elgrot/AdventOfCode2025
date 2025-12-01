# https://adventofcode.com/2025/day/1
def read_input(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]
       

def loop_over_rotation(starting_position, rotation_value, direction):
    zeros = 0
    current_position = starting_position
    for _ in range(rotation_value):
        if direction == 'R':
            current_position = (current_position + 1) % 100
        else:  # direction == 'L'
            current_position = (current_position - 1) % 100
        if current_position == 0:
            zeros += 1
    return zeros

starting_position = 50
pointing_zero = 0
for rotation in read_input('./input.txt'):
    rotation_value = int(rotation[1:])
    pointing_zero += loop_over_rotation(starting_position, rotation_value, rotation[0])
    if rotation[0] == 'R':
        starting_position += rotation_value
    elif rotation[0] == 'L':
        starting_position -= rotation_value
    starting_position %= 100

print(f"Final position: {starting_position}")
print(f"Number of times pointing to zero: {pointing_zero}")