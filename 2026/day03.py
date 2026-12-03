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
puzzle_day = 3
puzzle = Puzzle(year=year, day=puzzle_day)
print(puzzle.input_data[:200])

data_example = parse_input_lines(puzzle.examples[0].input_data)
data_full = parse_input_lines(puzzle.input_data)

# %% ---------------------- PART 1 ----------------------------
def part1(data):
    N = len(data)
    num_squares = 0
    for r in range(N):
        for c in range(N):
            if data[r][c] == '#':
                max_size = min(N - r, N - c)
                for s in range(1, max_size):
                    if data[r + s][c] == '#' and data[r][c + s] == "#" and data[r + s][c + s] == "#":
                        num_squares += 1

    return num_squares


# %% --------------------------------------------------
res_example = part1(data_example[:])
print(res_example)

# %% --------------------------------------------------
t0 = time.time()
res_full = part1(data_full[:])
t1 = time.time()
print(res_full)
print(f'{t1-t0}s')


# %% --------------------- PART 2 -----------------------------
def part2(data):
    N = len(data)
    trees = []
    for r in range(N):
        for c in range(N):
            if data[r][c] == '#':
                trees.append((r, c))

    num_squares = 0
    nT = len(trees)
    for i in range(nT):
        for j in range(i+1, nT):
            ri, ci = trees[i]
            rj, cj = trees[j]
            if cj <= ci:    # only looking for top edges
                continue
            dr = rj - ri
            dc = cj - ci

            r3, c3 = rj + dc, cj - dr
            r4, c4 = ri + dc, ci - dr

            if r3 >= 0 and r3 < N and c3 >= 0 and c3 < N and r4 >= 0 and r4 < N and c4 >= 0 and c4 < N:
                if data[r3][c3] == '#' and data[r4][c4] == '#':
                    num_squares += 1

    return num_squares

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
