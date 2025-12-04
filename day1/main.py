#!/usr/bin/env python3
from enum import Enum

with open('input.txt', 'r') as f:
    text = f.readlines()

class Dir(Enum):
    UNKNOWN = 1
    LEFT = 2
    RIGHT = 3

position = 50
zero_count = 0
for index, line in enumerate(text):
    line = line.strip()

    direction = Dir.UNKNOWN
    value = int(line[1:])
    if 'R' in line:
        direction = Dir.RIGHT
        position += value
    elif 'L' in line:
        direction = Dir.LEFT
        position -= value
    
    position = position % 100
    if position == 0:
        zero_count += 1
    # print(f'{line=}, {direction=}, {value=}')
print(zero_count)