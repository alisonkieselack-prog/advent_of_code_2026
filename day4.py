from aocd import get_data
from collections import defaultdict

day4data = get_data(day=4, year=2026)

# for each row count the number of letters 
# if 0 or 1 unique letters, count is 1
# if 2 unique letters, count is 2 (xy) if space between letters is even, or 3 if odd
# if 3 unique letters, 

def test_pattern(barcode, k): # k is the length of the solution to test

    barcode_dict = defaultdict(list)

    for ind, char in enumerate(barcode):
        barcode_dict[ind % k].append(char)

    results = []
    for key, values in barcode_dict.items():
        unique_values = set(values) - {'?'}
        count = len(unique_values)
        result = count < 2
        results.append(result)

    return all(results)

def test_all_barcodes(data):
    barcodes = data.split()

    results = []
    for barcode in barcodes:
        n = len(barcode)
        for k in range(1, n+1):
            if test_pattern(barcode, k):
                results.append(k)
                break

    return sum(results)

print(test_pattern("o??v???y", 5))

example="rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???"

print(test_all_barcodes(example))
print(test_all_barcodes(day4data))