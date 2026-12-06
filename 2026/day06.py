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
puzzle_day = 6
puzzle = Puzzle(year=year, day=puzzle_day)
print(puzzle.input_data[:200])

# %% --------------------------------------------------
# ========== PART 1 ==========
data_example = parse_input_lines(puzzle.examples[0].input_data)
data_full = parse_input_lines(puzzle.input_data)

# %% --------------------------------------------------
def part1(data):
    grid = nx.Graph()
    for L in data:
        source, targets = L.split('-')
        grid.add_node(source)
        for t in targets.split(','):
            grid.add_node(t)
            grid.add_edge(source, t)

    while grid.size() > 1:
        edge_nodes = []
        for node in grid.nodes():
            if len(list(grid.neighbors(node))) < 4:
                edge_nodes.append(node)
        grid.remove_nodes_from(edge_nodes)
        
    return list(grid.nodes)[0]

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

data_example = parse_input_lines(example2)

# %% --------------------------------------------------
def part2(data):
    G = nx.Graph()
    for L in data:
        source, targets = L.split('-')
        G.add_node(source)
        for t in targets.split(','):
            G.add_node(t)
            G.add_edge(source, t)

    N = int(np.sqrt(G.number_of_nodes()))

    # find three corners forming a coordinate frame
    corners = []
    for n in G.nodes():
        if len(list(G.neighbors(n))) == 2:
            corners.append(n)
    origin = corners[0]
    opposite_idx = np.argmax([nx.shortest_path_length(G, origin, n) for n in corners])
    corners.remove(corners[opposite_idx])
    row_ax = corners[1]
    col_ax = corners[2]

    # find the coordinates of the reference points in the axes
    ref_points = {} 
    for n in ['1', '2', '3', '2026']:
        r = (nx.shortest_path_length(G, n, origin) + nx.shortest_path_length(G, n, col_ax) - (N - 1)) // 2
        c = (nx.shortest_path_length(G, n, origin) + nx.shortest_path_length(G, n, row_ax) - (N - 1)) // 2
        ref_points[n] = (r, c)
    true_pos = [(47, 30), (29, 59), (56, 35)]

    # all rotations and flips
    M = N - 1
    variants = []
    variants.append([(ref_points[rp][0], ref_points[rp][1]) for rp in ['1', '2', '3', '2026']])
    variants.append([(M - ref_points[rp][0], ref_points[rp][1]) for rp in ['1', '2', '3', '2026']])
    variants.append([(ref_points[rp][0], M - ref_points[rp][1]) for rp in ['1', '2', '3', '2026']])
    variants.append([(M - ref_points[rp][0], M - ref_points[rp][1]) for rp in ['1', '2', '3', '2026']])
    variants.append([(ref_points[rp][1], ref_points[rp][0]) for rp in ['1', '2', '3', '2026']])
    variants.append([(M - ref_points[rp][1], ref_points[rp][0]) for rp in ['1', '2', '3', '2026']])
    variants.append([(ref_points[rp][1], M - ref_points[rp][0]) for rp in ['1', '2', '3', '2026']])
    variants.append([(M - ref_points[rp][1], M - ref_points[rp][0]) for rp in ['1', '2', '3', '2026']])

    # check which one fits
    for v in variants:
        d1 = np.unique([true_pos[0][0] - v[0][0], true_pos[1][0] - v[1][0], true_pos[2][0] - v[2][0]])
        d2 = np.unique([true_pos[0][1] - v[0][1], true_pos[1][1] - v[1][1], true_pos[2][1] - v[2][1]])
        if len(d1) == 1 and len(d2) == 1:
            ret_str = f"{v[3][0] + true_pos[0][0] - v[0][0]},{v[3][1] + true_pos[0][1] - v[0][1]}"

    return ret_str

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
