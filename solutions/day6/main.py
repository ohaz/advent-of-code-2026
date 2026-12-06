import os
import networkx as nx

def get_example_input():
    s = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
    return s.splitlines()

def get_input():
    with open('solutions/day6/input.txt') as f:
        return [x.strip() for x in f.readlines()]

def generate_graph(lines):
    graph = nx.Graph()
    for line in lines:
        s = line.split('-')
        left_id = int(s[0])
        graph.add_node(left_id)
        for right in s[1].split(','):
            right_id = int(right)
            graph.add_node(right_id)
            graph.add_edge(left_id, right_id)
    return graph

def task1():
    graph = generate_graph(get_input())
    while len(graph.nodes) > 1:
        new_graph = graph.copy()
        for node in graph.nodes:
            if graph.degree(node) == 1:
                new_graph.remove_node(node)
            if graph.degree(node) == 2:
                new_graph.remove_node(node)
        graph = new_graph
    return graph.nodes

def task2():
    return ''