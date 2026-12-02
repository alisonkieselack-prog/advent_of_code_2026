from aocd import get_data

day2data = get_data(day=2, year=2026)

def calculate_path_length(data):

    # convert roygbv to 012345
    replacements = {"r":"0",
                    "o":"1",
                    "y":"2",
                    "g":"3",
                    "b":"4",
                    "v":"5"}

    num_string = ""
    for letter in data:
        num_string += replacements[letter]

    numbers = [int(n) for n in num_string]

    count_list = []

    if numbers[0] == 0:
        count_list.append(6)
    else:
        count_list.append(numbers[0])

    for num in range(1, len(numbers)):
        diff = numbers[num] - numbers[num-1]

        if diff > 0:
            count_list.append(diff)
        elif diff == 0:
            count_list.append(6)
        elif diff < 0:
            count_list.append(6+diff)

    result = sum(count_list)

    return result

print(calculate_path_length(day2data))
# answer 1: 3368

# for part 2, reorder data in order RVBGYO

def reorder_data(data):
    order = "rvbgyo"
    alphabet = {y: x for x, y in enumerate(order)}
    reordered_data = sorted(data, key=lambda x: alphabet[x])
    return reordered_data

print(calculate_path_length(reorder_data("roygbvroygbvroygbv")))
print(calculate_path_length(reorder_data(day2data)))
# answer 2: 5629