import random
import time

# setting up
# top_floor = random.randint(5, 10)              change it later
top_floor = 10
height = range(1, top_floor + 1)
outside = {}
left = {}
# ___________________________________generating batches. dummy values for ranges, correct later
for floor in height:
    people = random.randint(0, 8)  # create inst of random number of ppl on each floor
    i = 0
    batch = []
    while i < people:
        destination_each = random.randint(1, top_floor)  # create destination for each person x
        if destination_each == floor:
            continue
        else:
            batch.append(destination_each)
        i += 1
    outside[floor] = batch
current_floor = 1
inside = []
empty = []
load = len(inside)
direction=0

for x in reversed(height):
    if x == current_floor:
        print(x, left[x], '++++', inside, '++++', outside[x])
    else:
        print(x, left[x], '++++', '    ', '++++', outside[x])
print(f'position {current_floor} load {load} direction {direction}')
print('_____________________________________')

# _________________________________start. initial load up________________________________
while current_floor <= top_floor:  # 1<5:20
    for x in reversed(outside[current_floor]):  # x=2,3,5 on 1st floor
        if load < 5:  # capacity=1,2,3,4
            if x > current_floor:
                inside.append(x)
                outside[current_floor].remove(x)
                load += 1
            elif x < current_floor:
                continue
    # __________________final print__________________________________
    for x in reversed(height):
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'position {current_floor} load {load} direction {direction}')
    print('_____________________________________')
    current_floor += 1
#________________________________________________________________
