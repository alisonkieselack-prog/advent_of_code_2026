from aocd import get_data

day1data = get_data(day=1, year=2026)

def count_numbers(data):
    num_list = [int(x) for x in data.split()]
    
    num_dict = {}
    for num in num_list:
        if num not in num_dict:
            num_dict[num] = 1
        else:
            num_dict[num] += 1

    sorted_dict = dict(sorted(num_dict.items(), key=lambda x: x[1], reverse=True))
    top_3 = list(sorted_dict)[:3]

    product = 1
    for num in top_3:
        product *= num

    return product 

print(count_numbers(day1data))