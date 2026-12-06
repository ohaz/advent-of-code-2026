import os
import re
import itertools
import math
import sys

def get_example_input():
    s = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
    return s.splitlines()

def get_input():
    with open('solutions/day5/input.txt') as f:
        return [x.strip() for x in f.readlines()]

def parse_input(text):
    PARSER = re.compile(r'\[([^\]]*)\]')
    return PARSER.findall(text)

def apply_instruction(number, instruction):
    if instruction == 'bksp':
        return number // 10
    if instruction == 'oct':
        return int(oct(number)[2:])
    if '->' in instruction:
        s = instruction.split('->')
        return int(str(number).replace(s[0], s[1]))
    if '/' in instruction:
        return number // int(instruction.strip("/"))
    if '*' in instruction:
        return number * int(instruction.strip("*"))
    else:
        return number * 10 + int(instruction)

def out_of_bounds_instruction(number, instruction):
    result = apply_instruction(number, instruction)
    if result // 10000 > 0:
        return number
    return result 

def task1():
    microwave_buttons = parse_input(get_input()[0])
    tasks = itertools.product(microwave_buttons, repeat=3)
    solutions = set()
    for task in tasks:
        value = 0
        for entry in task:
            value = apply_instruction(value, entry)
        solutions.add(value)
    return sum(solutions)

def recurse(value, cache, microwave_buttons):
    if value in cache:
        return
    cache.add(value)
    for instruction in microwave_buttons:
        new_value = out_of_bounds_instruction(value, instruction)
        if new_value in cache:
            continue
        recurse(new_value, cache, microwave_buttons)

def task2():
    sys.setrecursionlimit(10**6)
    microwave_buttons = parse_input(get_input()[0])
    cache = set()
    recurse(0, cache, microwave_buttons)
    return sum(cache)