import os
import itertools
try:
    from tqdm import tqdm
except:
    tqdm = lambda x: x

def get_example_input():
    s = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""
    return s.splitlines()

def get_input():
    with open('solutions/day4/input.txt') as f:
        return [x.strip() for x in f.readlines()]

POSSIBLE_KEYS = 'roygbv'

def find_pattern_1(line):
    for i in range(len(line)):
        copy = line
        potential_pattern = line[0:i+1]
        while copy.startswith(potential_pattern):
            copy = copy[len(potential_pattern):]
        if potential_pattern.startswith(copy):
            return len(potential_pattern)
    return len(line)

def deep_search(line):
    location = line.find("?")
    if location == -1:
        return find_pattern_1(line)
    
    results = []
    for key in POSSIBLE_KEYS:
        new_line = line[:location] + key + line[location+1:]
        results.append(deep_search(new_line))
    return min(results)

def create_pattern(line):
    # print('----------------', line, '----------------')
    return deep_search(line)
   

def task1():
    s = 0
    for line in get_input():
        t = create_pattern(line)
        s += t
    return s

def check_pattern_length(text, length):
    pattern = [None for x in range(length)]
    for index, c in enumerate(text):
        pattern_index = index % length
        if c == "?":
            continue
        if pattern[pattern_index] is None:
            pattern[pattern_index] = c
            continue
        if not pattern[pattern_index] == c:
            return False
    return True

def find_pattern_2(text):
    for i in tqdm(range(1, len(text))):
        if check_pattern_length(text, i):
            return i

def task2():
    actual_string = "".join([x.strip() for x in get_input()])
    return find_pattern_2(actual_string)
