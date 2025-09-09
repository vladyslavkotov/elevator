import string
import time
import os
import random
os.system('cls')
i = 0
top_floor = 5
height = range(1, top_floor + 1)
max_load = 5
inside = []
load = len(inside)
direction = 1
outside = {x: [] for x in reversed(height)}  # create empty list for each floor
left = {x: [] for x in reversed(height)}
path = []
current_floor = random.randint(1, top_floor)
turn_point_up = 0
turn_point_down = 0
sleep=0.5
pos=1

for floor in height:  # for each floor #1,2,3,4
    people = random.randint(2, 3)
    batch = [] # create container for ppl
    for x in range(people): # range(n) start with 0, so while it end with len+1, it returns n items. no +1 here
        floor_range = [y for y in height if y != floor]  # any floor except current floor choice range
        exit_range = random.sample(floor_range, 1)  # list, exit floor range for each
        exit = exit_range[0]
        batch.append(exit)
    outside[floor] = batch


while True:  # this will be infinite loop
    # ______________________________________________________ADD________________________________________________________
    wait_spacer = random.randint(5, 10)
    if wait_spacer == 8: # new yes/no signal each iter
        floor_range = [y for y in height if y != current_floor]  # any floor except current floor choice range
        add_new = random.randint(1, top_floor) #we allow for new person to appear at current floor

        if len(outside[add_new]) < 5:  # if < 5 ppl on this floor. this cap is not mandatory.
            exit_range = random.sample(floor_range, 1)  # exit floor range for each
            exit = exit_range[0]
            outside[add_new].append(exit)  # add new person
            path.append(add_new)  # add entry floor to path
    # ___________PRINT______________
    for x in reversed(height):
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'position {current_floor} load {load} path {path} direction {direction}')
    print('_____________________________________', i)
    time.sleep(sleep)
    os.system('cls')

    # ________________________________________________OUT__________________________________________________
    #doesnt change in either direction. if there are ppl inside who want out - they get out
    # for x in inside:
    #     if x == current_floor:
    #         left[current_floor].append(x)
    #         load -= 1
    # inside = [x for x in inside if x != current_floor] #applies at all times, large loop scope
    #___________PRINT______________
    for x in reversed(height):
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'position {current_floor} load {load} path {path} direction {direction}')
    print('_____________________________________', i)
    time.sleep(sleep)
    os.system('cls')
    # _________________________________________________IN__________________________________________________________
    #only ppl who want up enter when it goes up. you cant do without fork here
    #none of it matter until we figure out direction change pattern
    out = []
    for x in outside[current_floor]:
        if direction == 1: #if going up
            if load < 5 and x > current_floor:
                inside.append(x)
                load += 1
                out.append(x)
                path.pop(0) #incorrect
        elif direction==0:
            if load < 5 and x < current_floor:
                inside.append(x)
                load += 1
                out.append(x)
                path.pop(0) #incorrect
    outside[current_floor] = [x for x in outside[current_floor] if x not in out]  #when one of 2 conditions above is met,
    
    
    # __________________PRINT______________
    for x in reversed(height):
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'position {current_floor} load {load} path {path} direction {direction}')
    print('_____________________________________', i)
    time.sleep(sleep)
    os.system('cls')

    # __________________________________________________MOVEMENT______________________________________________
    if len(inside) > 0 and max(inside) > current_floor:
        current_floor += 1
        direction=1
    elif len(inside) > 0 and min(inside) < current_floor:
        current_floor -= 1
        direction=0

    #when someone inside, its simple. how do we figure out movement when ppl outside call it?
    elif len(inside)==0 and len(path)>0:
        if path[0]>current_floor:
            current_floor+=1
            direction=0
        elif path[0]<current_floor:
            current_floor-=1
            direction=0


#not sure how last set of condition works when path is empty
#when new person is added, pop path(0)
#one person per iter, so path[0] will always be the fresh one
#maybe add >1ppl add per iter