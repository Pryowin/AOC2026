

import sys
import os

def read_input(file) -> str:
    if not os.path.exists(file):
        print(f"File {file} does not exist.")
        sys.exit(1)

    with open(file, 'r') as f:
        data = f.read()
    
    return data
def move_robot(data, dict) -> int:
    sum = 0
    current_position = 0
    for char in data:
        print(f"Current position: {current_position}, char: {char}")
        if char in dict:
            move_to = dict[char]
            distance = (move_to - current_position)
            if distance <= 0:
                distance += 6
            print(f"Moving from {current_position} to {move_to}, distance: {distance}") 
            sum += distance 
            current_position = move_to
    return sum

def main():
    
    if len(sys.argv) == 1:
        file = "input.txt"
    else:
        file = sys.argv[1]

    data = read_input(file)
    dict = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    sum = move_robot(data, dict)
    print(f"Sum of the values: {sum}")
    
if __name__ == "__main__":
    main()
 