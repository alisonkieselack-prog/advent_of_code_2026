from aocd import get_data
from itertools import product

day5data = get_data(day=5, year=2026)

def test_combinations(data):
    buttons = data.split()
    results = {}
    for r in range(1, 4):
        for combination in product(buttons, repeat=r):
            result = microwave_fn(combination)
            results[combination] = result
    print(results)
    return sum(set(results.values()))

def microwave_fn(buttons): # list of buttons, n starting number
    n = 0
    for button in buttons:
        if button == '[1->9]':
            n = f_1_9(n)
        elif button == '[oct]':
            n = f_oct(n)
        elif button == '[*9]':
            n = f_x9(n)
        elif button == '[3]':
            n = f_3(n)
        elif button == '[0->9]':
            n = f_0_9(n)
        elif button == '[bksp]':
            n = f_bksp(n)
        elif button == '[/2]':
            n = f_dv2(n)
        elif button == '[*8]':
            n = f_x8(n)
        elif button == '[7]':
            n = f_7(n)

    return n

def f_1_9(n): # n an integer
    fn = str(n).replace('1', '9')
    return int(fn)

def f_oct(n):
    res = oct(n)[2:]
    return int(res) if len(res) < 5 else n

def f_x9(n):
    res = n * 9
    return res if len(str(res)) < 5 else n

def f_3(n):
    return int(str(n) + '3') if len(str(n) + '3') < 5 else n

def f_0_9(n):
    fn = str(n).replace('0', '9')
    return int(fn)

def f_bksp(n):
    if len(str(n)) > 1:
        return int(str(n)[:-1])
    else:
        return 0

def f_dv2(n):
    return n // 2

def f_x8(n):
    res = n * 8
    return res if len(str(res)) < 5 else n

def f_7(n):
    return int(str(n) + '7') if len(str(n) + '7') < 5 else n

# print(f_1_9(345678111))
# print(f_oct(26))
# print(f_3(26))
# print(f_3(0))
# print(f_0_9(5809769030))
# print(f_dv2(25))
# print(f_bksp(123456))
# print(f_7(25))
# print(f_7(0))

# buttons_list = ['[0->9]', '[*9]', '[3]']

# print(microwave_fn(buttons_list))

print(test_combinations(day5data))