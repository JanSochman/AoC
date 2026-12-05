# %% ----------------------------
import numpy as np
from aocd.models import Puzzle      # easy loading the puzzle data
from rich import print  # as rprint
import builtins                     # to get access to original print for print to file
# import parse                        # easy string parsing 
from parse import parse
from types import SimpleNamespace as sn
# from utils import StateMachine      # a skeleton for building a state machine and run it
from itertools import combinations  # returns all k-combinations of a list elements
from itertools import combinations_with_replacement
import re                           # for parsing using regular expressions
from anytree import Node, RenderTree    # for building trees
from scipy import ndimage
from scipy.spatial.distance import cdist
from scipy.optimize import milp, LinearConstraint
import copy
from collections import deque, Counter, defaultdict, namedtuple
import parsy as ps
import portion as P     # data structure and operations for intervals
import math
import matplotlib.pyplot as plt
from skimage.morphology import flood_fill
import cv2
from shapely.geometry import Polygon, Point, MultiPoint
from einops import rearrange
import networkx as nx
import heapq
import time
from tqdm import tqdm

# for regular expressions debugging: https://pythex.org/
# for a good graph visualization use GrapViz (https://dreampuf.github.io/GraphvizOnline) - just export the graph to their format

# %% --------------------------------------------------
def parse_input_lines(input):
    lines = input.split('\n')
    return lines

def parse_input_blocks(input):
    blocks = input.split('\n\n')
    return blocks

# %% --------------------------------------------------
year = 2026
puzzle_day = 5
puzzle = Puzzle(year=year, day=puzzle_day)
# print(puzzle.input_data[:200])

# %% --------------------------------------------------
# ========== PART 1 ==========
# data_example = parse_input_lines(puzzle.examples[0].input_data)
data_example = puzzle.examples[0].input_data
# data_full = parse_input_lines(puzzle.input_data)
data_full = puzzle.input_data

# %% --------------------------------------------------
def part1(data):
    buttons = [bs[1:-1] for bs in data.split()]
    numbers = set([0])
    progress = deque([('0', 0)])
    while progress:
        cur_num, num_presses = progress.popleft()
        num_presses += 1
        for button in buttons:
            if len(button) == 1:    # number
                new_num = str(int(cur_num + button))
            elif button[0] == "*":
                new_num = str(int(cur_num) * int(button[1]))
            elif button[0] == "/":
                new_num = str(int(cur_num) // int(button[1]))
            elif button == 'bksp':
                if len(cur_num) == 1:
                    new_num = '0'
                else:
                    new_num = cur_num[:-1]
            elif button == 'oct':
                new_num = oct(int(cur_num))[2:]
            else:
                new_num = cur_num.replace(button[0], button[3])

            numbers.add(int(new_num))
            if num_presses < 3:
                progress.append((new_num, num_presses))

    return sum(list(numbers))


# %% --------------------------------------------------
res_example = part1(data_example[:])
print(res_example)

# %% --------------------------------------------------
t0 = time.time()
res_full = part1(data_full[:])
t1 = time.time()
print(res_full)
print(f'{t1-t0}s')


# %% --------------------------------------------------
# ========== PART 2 ==========
example2 = data_example

# data_example = parse_input_lines(example2)

# %% --------------------------------------------------
def part2(data):
    buttons = [bs[1:-1] for bs in data.split()]
    numbers = set([0])
    progress = deque(['0'])
    while progress:
        cur_num = progress.popleft()
        for button in buttons:
            if len(button) == 1:    # number
                new_num = str(int(cur_num + button))
            elif button[0] == "*":
                new_num = str(int(cur_num) * int(button[1]))
            elif button[0] == "/":
                new_num = str(int(cur_num) // int(button[1]))
            elif button == 'bksp':
                if len(cur_num) == 1:
                    new_num = '0'
                else:
                    new_num = cur_num[:-1]
            elif button == 'oct':
                new_num = oct(int(cur_num))[2:]
            else:
                new_num = cur_num.replace(button[0], button[3])

            if int(new_num) in numbers or len(new_num) > 4:
                continue
            numbers.add(int(new_num))
            progress.append(new_num)

    return sum(list(numbers))

# %% --------------------------------------------------
res_example = part2(data_example[:])
print(res_example)

# %% --------------------------------------------------
t0 = time.time()
res_full = part2(data_full[:])
t1 = time.time()
print(res_full)
print(f'{t1-t0}s')

# %% --------------------------------------------------
