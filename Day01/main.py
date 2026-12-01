

import sys
import os

def read_input(file) -> list:
    if not os.path.exists(file):
        print(f"File {file} does not exist.")
        sys.exit(1)

    with open(file, 'r') as f:
        data = f.read()
    
    # Process the input data as needed
    # For example, you might want to store it in a global variable or return it
    
    return data.splitlines()

def count_occurrences(data: list, is_part_two: bool) -> list:
    size = int(max(data))
    
    counts = [0] * (size + 1)

    for datum in data:
        i = int(datum)
        counts[i] += 1

    for i in range(len(counts)):
        if counts[i] == 0:
            counts[i] = 9999 if is_part_two else 0
    return counts

def get_max_index(counts: list) -> int:
    return counts.index(max(counts))

def get_min_index(counts: list) -> int:
    return counts.index(min(counts))

def main():
    
    if len(sys.argv) == 1:
        file = "input.txt"
    else:
        file = sys.argv[1]
    is_part_two = False
    if len(sys.argv) > 2 and sys.argv[2] == "part2":
        is_part_two = True

    empty = 9999 if is_part_two else 0

    data = read_input(file)
    counts = count_occurrences(data, is_part_two)
    if is_part_two:
        least_common = [0] * 3
        least_common[0] = get_min_index(counts)
        counts[least_common[0]] = 9999
        least_common[1] = get_min_index(counts)
        counts[least_common[1]] = 9999
        least_common[2] = get_min_index(counts)
        print(least_common[0] * least_common[1] * least_common[2])
    else:
        most_common = [0] * 3
        most_common[0] = get_max_index(counts)
        counts[most_common[0]] = 0
        most_common[1] = get_max_index(counts)
        counts[most_common[1]] = 0
        most_common[2] = get_max_index(counts)  

        print(most_common[0] * most_common[1]* most_common[2])

if __name__ == "__main__":
    main()
 