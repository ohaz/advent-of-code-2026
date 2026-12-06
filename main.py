import importlib
import os
import sys

def run(name, task=-1):
    print(f'----- {name} -----')
    solution = importlib.import_module(f'solutions.{name}.main')
    if task == -1 or task == 1:
        print(f'Task 1: {solution.task1()}')
    if task == -1 or task == 2:
        print(f'Task 2: {solution.task2()}')

if __name__ == '__main__':
    to_run = sorted([x for x in os.listdir('solutions') if x.startswith('day')])
    task = -1
    if len(sys.argv) > 1:
        to_run = [f'day{sys.argv[1]}']
        if len(sys.argv) > 2:
            task = int(sys.argv[2])
    for runnable in to_run:
        run(runnable, task)
