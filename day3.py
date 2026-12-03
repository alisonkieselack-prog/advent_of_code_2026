from aocd import get_data
from itertools import combinations
import math

day3data = get_data(day=3, year=2026)

def count_squares(data):
    row_list = data.split()

    # this bit is translating the trees into [x,y] coordinates
    translated_data = []
    for n, row in enumerate(row_list):
        row_translate = [[n, index] for index, i in enumerate(row) if i == "#"]

        if row_translate != []:
            translated_data.append(row_translate)

        coords = [item for sublist in translated_data for item in sublist]

        coords = set(map(tuple, coords))

    square_count = 0
    for (x1, y1), (x2, y2) in combinations(coords, 2):

        if (x1 < x2 and y1 < y2) or (x2 < x1 and y2 < y1):

            right = max(x1, x2)
            top = max(y1, y2)
            left = min(x1, x2)
            bottom = min(y1, y2)

            if right - left == top - bottom and (right, top) in coords and (right, bottom) in coords and (left, top) in coords and (left, bottom) in coords:
                square_count += 1

    return square_count

print(count_squares(day3data))