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


class Passenger:
    def __init__(self, id, entry, exit):
        self.id = id
        self.entry = entry
        self.exit = exit

    def set_id(self):
        self.id = id

    def set_exit(self):
        self.exit = exit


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
os.system('cls')  # #===========================================================================================================
while True:
    #OUT
    #doesnt change in either direction. if there are ppl inside who want out - they get out
    for x in inside:
        if x == pos:
            left[pos].append(x)
            load -= 1
    inside = [x for x in inside if x != pos] #applies at all times, no limitations on how many people can get out. large loop scope
    for x in reversed(height):
        if x == pos:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'pos {pos} load {load} direction {direction}')
    print('____________________________________', i)
#===========================================================================================================
    #IN
    out = []
    for x in outside[pos]:
        if direction == 1:  # if going up
            if load < 5 and x > pos:
                inside.append(x)
                load += 1
                out.append(x)
        elif direction==-1:
            if load < 5 and x < pos:
                inside.append(x)
                load += 1
                out.append(x)

    outside[pos] = [x for x in outside[pos] if x not in out]
    # __________________PRINT______________
    for x in reversed(height):
        if x == pos:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'pos {pos} load {load} direction {direction}')
    print('____________________________________', i)




    i+=1
