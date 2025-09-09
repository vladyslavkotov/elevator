import string
import time
import os
import random

i = 0
top_floor = 10
height = range(1, top_floor + 1)
inside = []
load = len(inside)
max_load = 5
direction = 0
# 0=doesnt move, 1=up, -1=down
outside = {x: [] for x in reversed(height)}  # create empty list for each floor
left = {x: [] for x in reversed(height)}  # create empty list for each floor
path = []
pos = 1
turn_point_up = 0
turn_point_down = 0
sleep = 0.5
os.system('cls')
letters = string.ascii_lowercase
id = ''.join(random.choice(letters) for m in range(2))


for floor in height:
    # create inst of random number of ppl on each floor
    people = random.randint(0, 5)
    i = 0
    batch = []
    # create container for ppl
    for x in range(people):
        # range(n) start with 0, so while it end with len+1, it returns n items. no +1 here
        destination_each = random.randint(1, top_floor)
        if destination_each == floor:
            continue
        else:
            batch.append(destination_each)
    outside[floor] = batch
for x in reversed(height):
    if x == pos:
        print(x, left[x], '++++', inside, '++++', outside[x])
    else:
        print(x, left[x], '++++', '    ', '++++', outside[x])
print(f'pos {pos} load {load} direction {direction}')
print('____________________________________', i)
time.sleep(sleep)
os.system('cls')