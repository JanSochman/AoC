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
# ========== PART 1 ==========
year = 2026
puzzle_day = 2
puzzle = Puzzle(year=year, day=puzzle_day)
print(puzzle.input_data[:200])

data_example = parse_input_lines(puzzle.examples[0].input_data)
data_full = parse_input_lines(puzzle.input_data)

data_example = ['obbvb']

# %% --------------------------------------------------
def part1(data):
    way_points = 'r' + data[0]
    trtable = str.maketrans({"r": "0", "o": "1", "y": "2", "g": "3", "b": "4", "v": "5"})
    way_points = [int(wp) for wp in way_points.translate(trtable)]
    dist = 0
    for wp1, wp2 in zip(way_points[:-1], way_points[1:]):
        d = wp2 - wp1
        dist += d + (d <= 0) * 6
    return dist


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
data_example = ['rybryb']
# data_example = ['rvvvbg']
# data_example = ['roygbvroygbvroygbv']
# data_example = ['groovyyoyo']
def part2(data):
    counts = Counter('r' + data[0])
    # distance between same color way-points
    dist = sum([(v-1) * 6 for v in counts.values()])

    way_points = "".join(counts.keys())     # existing colors
    all_way_points = 'vbgyo'    # longest order for longest path between way-points

    way_points = "".join([wp for wp in all_way_points if wp in way_points])   # sort existing into optimal order

    dist += part1([way_points])

    return dist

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
