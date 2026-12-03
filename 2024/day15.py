# %% ----------------------------
import numpy as np
from aocd.models import Puzzle      # easy loading the puzzle data
from rich import print
# import parse                        # easy string parsing 
from parse import parse
from types import SimpleNamespace as sn
# from utils import StateMachine      # a skeleton for building a state machine and run it
from itertools import combinations  # returns all k-combinations of a list elements
import re                           # for parsing using regular expressions
from anytree import Node, RenderTree    # for building trees
from scipy import ndimage
from scipy.spatial.distance import cdist
import copy
from collections import deque, Counter, defaultdict, namedtuple
import parsy as ps
import portion as P     # data structure and operations for intervals
import math
import matplotlib.pyplot as plt
from skimage.morphology import flood_fill
import cv2
from shapely.geometry import Polygon
from einops import rearrange
import networkx as nx
import heapq
import string

# for regular expressions debugging: https://pythex.org/

# %% --------------------------------------------------
def parse_input(input):
    lines = input.split('\n')
    return lines

# %% --------------------------------------------------
# ========== PART 1 ==========
year = 2024
puzzle_day = 15
puzzle = Puzzle(year=year, day=puzzle_day)
print(puzzle.input_data[:200])

example1 = """##########
#..O..O.O#
#......O.#
#.OO..O.O#
#..O@..O.#
#O#..O...#
#O..O..O.#
#.OO.O.OO#
#....O...#
##########

<vv>^<v^>v>^vv^v>v<>v^v<v<^vv<<<^><<><>>v<vvv<>^v^>^<<<><<v<<<v^vv^v>^
vvv<<^>^v^^><<>>><>^<<><^vv^^<>vvv<>><^^v>^>vv<>v<<<<v<^v>^<^^>>>^<v<v
><>vv>v^v^<>><>>>><^^>vv>v<^^^>>v^v^<^^>v^^>v^<^v>v<>>v^v^<v>v^^<^^vv<
<<v<^>>^^^^>>>v^<>vvv^><v<<<>^^^vv^<vvv>^>v<^^^^v<>^>vvvv><>>v^<<^^^^^
^><^><>>><>^^<<^^v>>><^<v>^<vv>>v>>>^v><>^v><<<<v>>v<v<v>vvv>^<><<>^><
^>><>^v<><^vvv<^^<><v<<<<<><^v<<<><<<^^<v<^^^><^>>^<v^><<<^>>^v<v^v<v^
>^>>^v>vv>^<<^v<>><<><<v<<v><>v<^vv<<<>^^v^>^^>>><<^v>>v^v><^^>>^<>vv^
<><^^>^^^<><vvvvv^v<v<<>^v<v>v<<^><<><<><<<^^<<<^<<>><<><^^^>^^<>^>v<>
^^>vv<^v^v<vv>^<><v<^v>^^^>>>^^vvv^>vvv<>>>^<^>>>>>^<<^v>^vvv<>^<><<v>
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^"""


data_example = parse_input(example1)
data_full = parse_input(puzzle.input_data)

# %% --------------------------------------------------
def part1(data):
    data_end_row = 0
    for row in range(0, len(data)):
        if not data[row]:
            data_end_row = row
            break
    warehouse = np.array([list(r) for r in data[:data_end_row]])
    instructions = ''.join([d.strip() for d in data[data_end_row+1:]])
    pos_r, pos_c = np.where(warehouse == '@')
    pos_r = pos_r[0]
    pos_c = pos_c[0]
    warehouse[pos_r, pos_c] = '.'

    dir = {'^': (-1, 0), 'v': (1, 0), '<': (0, -1), '>': (0, 1)}
    for i in list(instructions):
        dr, dc = dir[i]

        if warehouse[pos_r + dr, pos_c + dc] == '.':
            pos_r += dr
            pos_c += dc
            continue
        
        if warehouse[pos_r + dr, pos_c + dc] == '#':
            continue
        
        r = pos_r + dr
        c = pos_c + dc
        while warehouse[r, c] != '.' and warehouse[r, c] != '#':
            r += dr
            c += dc
        if warehouse[r, c] == '#':
            continue
        warehouse[r, c] = 'O'
        warehouse[pos_r + dr, pos_c + dc] = '.'
        pos_r += dr
        pos_c += dc
        
    # print(warehouse)

    gps_sum = 0
    for r in range(warehouse.shape[0]):
        for c in range(warehouse.shape[1]):
            if warehouse[r, c] == 'O':
                gps_sum += 100 * r + c

    return gps_sum


# %% --------------------------------------------------
res_example = part1(data_example[:])
print(res_example)

# %% --------------------------------------------------
res_full = part1(data_full[:])
print(res_full)

# %% --------------------------------------------------
# ========== PART 2 ==========
example2 = example1
# example2 = """#######
# #...#.#
# #.....#
# #..OO@#
# #..O..#
# #.....#
# #######

# <vv<<^^<<^^
# """

data_example = parse_input(example2)

# %% --------------------------------------------------
def part2(data):
    data_end_row = 0
    for row in range(0, len(data)):
        if not data[row]:
            data_end_row = row
            break

    tr = str.maketrans({'#': '##', 'O': '[]', '.': '..', '@': '@.'})
    warehouse = np.array([list(r.translate(tr)) for r in data[:data_end_row]])
    print(["".join(list(r)) for r in warehouse])
    instructions = ''.join([d.strip() for d in data[data_end_row+1:]])
    pos_r, pos_c = np.where(warehouse == '@')
    pos_r = pos_r[0]
    pos_c = pos_c[0]
    warehouse[pos_r, pos_c] = '.'

    dir = {'^': (-1, 0), 'v': (1, 0), '<': (0, -1), '>': (0, 1)}
    for i in list(instructions):
        dr, dc = dir[i]

        if warehouse[pos_r + dr, pos_c + dc] == '.':
            pos_r += dr
            pos_c += dc
            continue
        
        if warehouse[pos_r + dr, pos_c + dc] == '#':
            continue
        
        r = pos_r + dr
        c = pos_c + dc
        if i in '<>':
            while warehouse[r, c] != '.' and warehouse[r, c] != '#':
                c += dc
            if warehouse[r, c] == '#':
                continue
            if c > pos_c:
                warehouse[r, pos_c + 2:c+1] = warehouse[r, pos_c + 1:c]
            else:
                warehouse[r, c:pos_c-1] = warehouse[r, c+1:pos_c]
            warehouse[pos_r + dr, pos_c + dc] = '.'
            pos_r += dr
            pos_c += dc
        else:   # ^v and hitting a box
            frontier = set([(r, c)])
            boxes = set()
            its = 0
            if warehouse[r, c] == "[":
                frontier.add((r, c+1))
                boxes.add((r, c, '['))
                boxes.add((r, c+1, ']'))
            else:
                frontier.add((r, c-1))
                boxes.add((r, c, ']'))
                boxes.add((r, c-1, '['))
            while True:
                empty_space = True
                wall = False
                for fr, fc in frontier:
                    if warehouse[fr+dr, fc] == "#":
                        wall = True
                    if warehouse[fr+dr, fc] != '.':
                        empty_space = False
                if wall:
                    break
                if empty_space:
                    # move
                    for br, bc, bt in boxes:
                        warehouse[br, bc] = '.'
                    for br, bc, bt in boxes:
                        warehouse[br + dr, bc] = bt
                    pos_r += dr
                    pos_c += dc
                    break
                new_frontier = set()
                for fr, fc in frontier:
                    if warehouse[fr+dr, fc] == '[':
                        new_frontier.update([(fr+dr, fc), (fr+dr, fc+1)])
                        boxes.add((fr+dr, fc, '['))
                        boxes.add((fr+dr, fc+1, ']'))
                    elif warehouse[fr+dr, fc] == ']':
                        new_frontier.update([(fr+dr, fc), (fr+dr, fc-1)])
                        boxes.add((fr+dr, fc, ']'))
                        boxes.add((fr+dr, fc-1, '['))
                    else:
                        new_frontier.add((fr, fc))
                frontier = new_frontier
                
    warehouse[pos_r, pos_c] = '@'
    print(["".join(list(r)) for r in warehouse])

    gps_sum = 0
    for r in range(warehouse.shape[0]):
        for c in range(warehouse.shape[1]):
            if warehouse[r, c] == '[':
                gps_sum += 100 * r + c

    return gps_sum

# %% --------------------------------------------------
res_example = part2(data_example[:])
print(res_example)

# %% --------------------------------------------------
res_full = part2(data_full[:])
print(res_full)

# %% --------------------------------------------------