import string
import time
import os
import random
os.system('cls')
i = 0
top_floor = 10
height = range(1, top_floor + 1)
max_ppl = 5
inside = []
load = len(inside)
direction = 0
outside = {x: [] for x in reversed(height)}  # create empty list for each floor
left = {x: [] for x in reversed(height)}
path = []
current_floor = random.randint(1, top_floor) #elev starts at random floor #e g 5
turn_point_up = 0
turn_point_down = 0
sleep=0.5

def print_result():
    for x in reversed(height):
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'position {current_floor} load {load} path {path} direction {direction}')
    print('_____________________________________', i)
    time.sleep(sleep)
    os.system('cls')

while True:  # this will be infinite loop
    # ______________________________________________________ADD________________________________________________________
    wait_spacer = random.randint(5, 10)
    if wait_spacer == 8: # new yes/no signal each iter
        floor_range = [y for y in height if y != current_floor]  # any floor except current floor choice range
        add_new = random.randint(1, top_floor) #we allow for new person to appear at current floor
        exit_range = random.sample(floor_range, 1)  # exit floor range for each
        exit = exit_range[0]
        outside[add_new].append(exit)  # add new person
        path.append(add_new)  # add entry floor to path
    print_result()
    # ________________________________________________OUT__________________________________________________
    #doesnt change in either direction. if there are ppl inside who want out - they get out
    for x in inside:
        if x == current_floor:
            left[current_floor].append(x)
            load -= 1
    inside = [x for x in inside if x != current_floor] #applies at all times, large scope
    print_result()
    # _________________________________________________IN__________________________________________________________
    go_in = [] #those who left
    if path[0]==current_floor:
        path.pop(0)
        for x in outside[current_floor]:
            if direction==2:
                if load < 5 and x > current_floor:
                    inside.append(x)
                    load += 1
                    go_in.append(x)
            elif direction==1:
                if load < 5 and x < current_floor:
                    inside.append(x)
                    load += 1
                    go_in.append(x)
    path=[x for x in path if x != current_floor] #we should not remove path if capacity>5 and some ppl got left out
    outside[current_floor] = [x for x in outside[current_floor] if x not in go_in]  #when one of 2 conditions above is met, we remove ppl who left

    # __________________________________________________MOVEMENT______________________________________________
    if load == 0 and len(path) == 0:
        direction=0
    elif load == 0 and len(path) > 0:
        if path[0] > current_floor:
            current_floor += 1
            direction = 2
        elif path[0] < current_floor:
            current_floor -= 1
            direction = 1
    elif load>0 and len(path)==0:
        if max(inside) > current_floor:
            current_floor += 1
            direction = 2
        elif min(inside) < current_floor:
            current_floor -= 1
            direction = 1

    i += 1

#not sure how last set of condition works when path is empty
#when new person is added, pop path(0)
#one person per iter, so path[0] will always be the fresh one
#maybe add >1ppl add per iter