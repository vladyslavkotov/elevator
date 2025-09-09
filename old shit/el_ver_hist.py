#5.39 EST Feb 17
import time
import os

import random

os.system('cls')
top_floor = 10
height = range(1, top_floor + 1)

max_ppl = 5

inside = []
load = len(inside)
direction = 1
current_floor = random.randint(1, top_floor)

outside = {x: [] for x in reversed(height)}
left = {x: [] for x in reversed(height)}
i = 0
directions=[]
while i < 10:
    wait_spacer = random.randint(5, 10)
    if wait_spacer==8:
        for x in outside:
            add = random.randint(0, 1)
            destination_each = random.randint(1, top_floor)
            if add == 1 and len(outside[x]) < max_ppl:
                outside[x].append(destination_each)
            else:
                pass

    for x in reversed(height):  # just printing
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'position {current_floor} load {load} direction {direction}')
    print('_____________________________________________')

    time.sleep(1)
    os.system('cls')
    i += 1

# loop
# add 1 random person at each iteration on a random floor until max is reached.
# print building in a loop, with each iteration adding more ppl
# there might not be any ppl on some floors
#adding people every iteration is too much. unrealistic = no elevator can possibly process this many ppl
#we can use iterator current floor +=1 to animate it nicely. elevators dont jump over floors

#====================================================================================================================