import random
import time
import sys

top_floor = 5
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
    left[floor] = []
current_floor = 1
inside = []
load = len(inside)
direction=1

for x in reversed(height):
    if x == current_floor:
        print(x, left[x], '++++', inside, '++++', outside[x])
    else:
        print(x, left[x], '++++', '    ', '++++', outside[x])
print('_____________________________________________')
print('capacity', load, '    ', 'current_floor', current_floor)
print('_____________________________________________')
while current_floor <= top_floor:  # list.remove() doesnt work
    # _______OUT________
    out=[]
    for x in inside:
        if x==current_floor:
            left[current_floor].append(x)
            load -=1
        elif load == 5 or x < current_floor:
            continue
    inside = [x for x in inside if x != current_floor]
    #_____________IN________________
    for x in outside[current_floor]:
        if load<5 and x > current_floor:
            inside.append(x)
            load +=1
            out.append(x)
    outside[current_floor] = [x for x in outside[current_floor] if x not in out]

    # __________________final print__________________________________
    for x in reversed(height):
        if x == current_floor:
            print(x,left[x],  '++++', inside, '++++', outside[x])
        else:
            print(x,left[x], '++++', '    ', '++++', outside[x])
    print('_____________________________________________')
    print('capacity', load, '    ', 'current_floor', current_floor)
    print('_____________________________________________')
    current_floor += 1 #incorrect iterator. doesnt skip empty floors
