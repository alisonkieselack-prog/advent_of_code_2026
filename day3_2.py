from aocd import get_data
from itertools import combinations
import math

day3data = get_data(day=3, year=2026)

def get_coords(data):
    rows = data.split()

    coords = {
        (row, col)
        for row, line in enumerate(rows)
        for col, char in enumerate(line)
        if char == "#"
    }

    return coords

def complete_square_from_2_points(v1, v2):

    x1, y1 = v1 
    x2, y2 = v2

    midpt = [(x1+x2)/2, (y1+y2)/2]
    half_diagonal = [(x2-x1)/2, (y2-y1)/2]
    v3 = (midpt[0] - half_diagonal[1], midpt[1] + half_diagonal[0])
    v4 = (midpt[0] + half_diagonal[1], midpt[1] - half_diagonal[0])

    return v3, v4

def check_for_squares(data):
    coords = get_coords(data)

    squares = set()

    for v1, v2 in combinations(coords, 2):
        v3, v4 = complete_square_from_2_points(v1, v2)

        if v3 in coords and v4 in coords:
            square = tuple(sorted([v1, v2, v3, v4]))
            squares.add(square)

    return len(squares)

example = "#######\n#######\n#######\n#######\n#######\n#######\n#######"
example2 = "#.###\n.##.#\n##.##\n.#.#.\n.##.#"

print(check_for_squares(example))
print(check_for_squares(example2))
print(check_for_squares(day3data))