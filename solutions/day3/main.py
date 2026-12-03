import os
from pprint import pprint

def get_example_input():
    s = """#######
#######
#######
#######
#######
#######
#######"""
    return s.splitlines()

def get_input():
    with open('solutions/day3/input.txt') as f:
        return [x.strip() for x in f.readlines()]

def task1():
    grid = get_input()
    squares = 0
    for x, line in enumerate(grid):
        for y, entry in enumerate(line):
            if entry == '.' or y == len(line) - 1:
                continue
            for y2, candidate in enumerate(line[y+1:]):
                if candidate == '.':
                    continue
                distance = y2 + 1
                if x + distance >= len(grid):
                    continue
                if grid[x+distance][y] == '#' and grid[x+distance][y2 + y + 1] == '#':
                    squares += 1
    return squares

def generate_coordinates(grid):
    coordinates = set()
    for x, line in enumerate(grid):
        for y, entry in enumerate(line):
            if entry == '#':
                coordinates.add((x,y))
    return coordinates

def distance(coordinate1, coordinate2):
    return (abs(coordinate2[1] - coordinate1[1]), abs(coordinate2[0] - coordinate1[0]))

def absdistance(distance):
    return distance[0] + distance[1]

def print_squares(squares, size):
    for square in squares:
        print('----------------------')
        print_square(square, size)

def print_square(square, size):
    for x in range(size):
        for y in range(size):
            if (x,y) in square:
                print("#", end='')
            else:
                print('.', end='')
        print()

def task2():
    coordinates = generate_coordinates(get_input())
    squares = set()
    for coordinate in coordinates:
        for other_coordinate in coordinates:
            if coordinate == other_coordinate:
                continue
            if other_coordinate[1] < coordinate[1]:
                continue
            distance_between = distance(other_coordinate, coordinate)
            other_point_1 = (coordinate[0] - distance_between[0], coordinate[1] + distance_between[1])
            other_point_2 = (other_coordinate[0] - distance_between[0], other_coordinate[1] + distance_between[1])
            if not len(set([coordinate, other_coordinate, other_point_1, other_point_2])) == 4:
                continue

            if other_point_1 in coordinates and other_point_2 in coordinates:
                if not absdistance(distance(coordinate, other_point_2)) == absdistance(distance(other_coordinate, other_point_1)):
                    continue
                points = sorted((coordinate, other_coordinate, other_point_1, other_point_2), key=lambda k: (k[0], k[1]))
                squares.add(tuple(points))
    #pprint(squares)

    #print_squares(squares, len(get_example_input()))
    return len(squares)
