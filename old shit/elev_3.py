import random
import time
import os

top_floor = 5
height = range(1, top_floor + 1) #do we need this?
outside = {}
left = {}
current_floor=random.randint(1,top_floor)
max_ppl=5
# ___________________________________generating batches. dummy values for ranges, correct later
# for floor in height:
#     people = random.randint(0, 8)  # create inst of random number of ppl on each floor
#     i = 0
#     batch = []
#     while i < people:
#         destination_each = random.randint(1, top_floor)  # create destination for each person x
#         if destination_each == floor:
#             continue
#         else:
#             batch.append(destination_each)
#         i += 1
#     outside[floor] = batch
#     left[floor] = []
inside = []
load = len(inside)
direction=1
destination_each = random.randint(1, top_floor)
i=0
while i<10:
    for x in reversed(height):
        a=[outside[x]]
        a.insert(0,destination_each)
    for x in reversed(height): #just printing
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print('_____________________________________________')
    print(f'position {current_floor} load {load} direction {direction}')
    print('_____________________________________________')
    i+=1

