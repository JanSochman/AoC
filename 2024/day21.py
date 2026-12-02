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
year = 2024
puzzle_day = 21
puzzle = Puzzle(year=year, day=puzzle_day)
print(puzzle.input_data[:200])

data_example = parse_input_lines(puzzle.examples[0].input_data)
data_full = parse_input_lines(puzzle.input_data)

# %% --------------------------------------------------
# ========== PART 1 ==========
nkpad = nx.DiGraph()

# 'A' is represented as 10 at the numerical kpad
nkpad.add_nodes_from([i for i in range(11)])
nkpad.add_edges_from([(4, 7), (5, 8), (6, 9), (1, 4), (2, 5), (3, 6), (0, 2), (10, 3)], key='^')
nkpad.add_edges_from([(7, 4), (8, 5), (9, 6), (4, 1), (5, 2), (6, 3), (2, 0), (3, 10)], key='v')
nkpad.add_edges_from([(7, 8), (4, 5), (1, 2), (8, 9), (5, 6), (2, 3), (0, 10)], key='>')
nkpad.add_edges_from([(8, 7), (5, 4), (2, 1), (9, 8), (6, 5), (3, 2), (10, 0)], key='<')

dkpad = nx.DiGraph()
dkpad.add_nodes_from("<v>^A")
dkpad.add_edges_from([('v', '^'), ('>', 'A')], key='^')
dkpad.add_edges_from([('^', 'v'), ('A', '>')], key='v')
dkpad.add_edges_from([('<', 'v'), ('v', '>'), ('^', 'A')], key='>')
dkpad.add_edges_from([('v', '<'), ('>', 'v'), ('A', '^')], key='<')


def robot_chain(in_code, cur_level, max_level):
    if cur_level == max_level:
        return len(in_code)

    in_code = 'A' + in_code

    total_len = 0
    for i in range(len(in_code)-1):
        c1 = in_code[i]
        c2 = in_code[i+1]
        if solved[cur_level][c1 + c2] > 0:
            total_len += solved[cur_level][c1 + c2]
            continue

        min_len = np.inf
        for p in nx.all_shortest_paths(dkpad, c1, c2):
            k = "".join([dkpad[e[0]][e[1]]['key'] for e in zip(p[:-1], p[1:])]) + "A"
            p_len = robot_chain(k, cur_level+1, max_level)
            min_len = min(p_len, min_len)
        solved[cur_level][c1+c2] = min_len
        total_len += min_len

    return total_len


def part1(data, num_dpads):
    total_len = 0
    for L in data:
        # numerical keypad
        L = 'A' + L     # we always start at 'A'
        codes = ['']
        for i in range(len(L)-1):
            a = int(L[i], 16)       # to convert 'A' to 10
            b = int(L[i+1], 16)
            new_codes = []
            for p in nx.all_shortest_paths(nkpad, a, b):
                k = "".join([nkpad[e[0]][e[1]]['key'] for e in zip(p[:-1], p[1:])]) + "A"
                for code in codes:
                    new_codes.append(code + k)
            codes = new_codes

        # recurrent evaluation of the dpads
        min_len = np.inf
        for code in codes:
            cur_len = robot_chain(code, 0, num_dpads - 1)
            min_len = min(cur_len, min_len)
        print(L[1:], min_len)

        total_len += int(L[1:-1]) * min_len

    return total_len


# %% --------------------------------------------------
num_dpads = 3
solved = [defaultdict(lambda: 0) for _ in range(num_dpads)]

res_example = part1(data_example[:], num_dpads)
print(res_example)

# %% --------------------------------------------------
t0 = time.time()
res_full = part1(data_full[:], 3)
t1 = time.time()
print(res_full)
print(f'{t1-t0}s')


# %% --------------------------------------------------
# ========== PART 2 ==========
def part2(data, num_dpads):
    return part1(data, num_dpads)
            

# %% --------------------------------------------------
num_dpads = 26
solved = [defaultdict(lambda: 0) for _ in range(num_dpads)]

res_example = part2(data_example[:], num_dpads)
print(res_example)

# %% --------------------------------------------------
t0 = time.time()
res_full = part2(data_full[:], num_dpads)
t1 = time.time()
print(res_full)
print(f'{t1-t0}s')

# %% --------------------------------------------------
