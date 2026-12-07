import os
import re

def get_example_input():
    s = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
    return s.splitlines()

def get_input():
    with open('solutions/day7/input.txt') as f:
        return [x.strip() for x in f.readlines()]

EXACT_COORDINATE = re.compile(r'([A-Z]+) is at ([^,]+),(.*)')
OFFSET_COORDINATE = re.compile(r'([A-Z]+) is ([+-][^,]+),([+-][^\s]+) from ([A-Z]+)')
BETWEEN_COORDINATE = re.compile(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)')

class Point():
    def __init__(self, name):
        self.name = name
        self.location = None
        self.required = set()
        self.between = []
        self.offset = []
    
    def add_exact_location(self, x, y):
        self.location = (x,y)
    
    def resolve(self):
        self.resolve_offset()
        self.resolve_between()

    def add_offset(self, offset_x, offset_y, other: Point):
        self.offset.append((other, offset_x, offset_y))
        self.required.add(other)
        self.resolve_offset()

    def resolve_offset(self):
        for offset in self.offset:
            other = offset[0]
            if other.location is not None:
                self.location = other.location[0] + offset[1], other.location[1] + offset[2]
                self.required.remove(other)
    
    def add_between(self, other1, other2):
        self.between.append((other1, other2))
        self.required.add(other1)
        self.required.add(other2)
        self.resolve_between()

    def resolve_between(self):
        for between in self.between:
            other1, other2 = between
            if other1.location is not None and other2.location is not None:
                self.location = (other1.location[0] + other2.location[0]) // 2, (other1.location[1] + other2.location[1]) // 2
                self.required.remove(other1)
                self.required.remove(other2)

def get_point(points, name):
    if points.get(name, None) is None:
        points[name] = Point(name)
    return points[name]

def parse(line, points):
    if result := EXACT_COORDINATE.fullmatch(line):
        target = result.group(1)
        x, y = int(result.group(2)), int(result.group(3))
        p = get_point(points, target)
        p.add_exact_location(x,y)
    elif result := OFFSET_COORDINATE.fullmatch(line):
        target = result.group(1)
        offset_x, offset_y = int(result.group(2)), int(result.group(3))
        source = result.group(4)
        p = get_point(points, target)
        source_p = get_point(points, source)
        p.add_offset(offset_x, offset_y, source_p)
    elif result := BETWEEN_COORDINATE.fullmatch(line):
        target = result.group(1)
        source1 = result.group(2)
        source2 = result.group(3)
        p = get_point(points, target)
        p.add_between(get_point(points, source1), get_point(points, source2))
    else:
        print("incorrect statement:", line)

def recurse(point):
    if point.location is not None:
        return
    for required in point.required:
        recurse(required)
    point.resolve()

def task1():
    points = {}
    for line in get_input():
        parse(line, points)
    recurse(points['SHOVEL'])
    return points['SHOVEL'].location

def task2():
    points = {}
    for line in get_input():
        parse(line, points)
    # Not working yet, need to use between / offset of others for each step too
    recurse(points['X'])
    return points['X'].location