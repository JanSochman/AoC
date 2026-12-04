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
puzzle_day = 4
puzzle = Puzzle(year=year, day=puzzle_day)
print(puzzle.input_data[:200])

# %% --------------------------------------------------
# ========== PART 1 ==========
data_example = parse_input_lines(puzzle.examples[0].input_data)
data_full = parse_input_lines(puzzle.input_data)

# %% --------------------------------------------------
def part1(data):
    total_len = 0
    for bcode in data:
        bL = len(bcode)
        for L in range(1, bL+1):
            pr = "?" * L
            fits = True
            for i in range(bL):
                if bcode[i] == '?':
                    continue
                idx = i % L
                if pr[idx] == bcode[i] or pr[idx] == '?':
                    pr = pr[:idx] + bcode[i] + pr[idx + 1:]
                else:
                    fits = False
                    break
            if fits:
                total_len += L
                # print(bcode, L)
                break
        
    return total_len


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
example2 = """rro??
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
?r??v?r
"""

data_example = parse_input_lines(example2)

# %% --------------------------------------------------
def part2(data):
    total_len = 0
    bcode = "".join(data)
    bL = len(bcode)
    for L in range(1, bL+1):
        pr = "?" * L
        fits = True
        for i in range(bL):
            if bcode[i] == '?':
                continue
            idx = i % L
            if pr[idx] == bcode[i] or pr[idx] == '?':
                pr = pr[:idx] + bcode[i] + pr[idx + 1:]
            else:
                fits = False
                break
        if fits:
            total_len += L
            break
        
    return total_len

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
