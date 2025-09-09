import string
import time
import os
import random
i = 0
def print_result():
    for x in reversed(height):
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'position {current_floor} load {load} path {path}')
    print('_____________________________________________',i)

    time.sleep(1)
    os.system('cls')

os.system('cls')

top_floor = 10
height = range(1, top_floor + 1)
max_ppl = 5
inside = []
load = len(inside)
direction = 1
outside = {x: [] for x in reversed(height)}  # create empty list for each floor
left = {x: [] for x in reversed(height)}
path = []
current_floor = random.randint(1, top_floor)
turn_point_up = 0
turn_point_down = 0
while i < 20:  # this will be infinite loop
    # ______________________ADDING PEOPLE_____________________________
    wait_spacer = random.randint(5, 10)  # new yes/no signal each iter
    if wait_spacer == 8:
        floor = [y for y in height if y != current_floor]  # exit choice range except current floor
        add_new = random.randint(1, top_floor) #can add person on any floor
        exit_range = random.sample(floor, 1)
        exit = exit_range[0] #exit for each
        outside[add_new].append(exit)  # add new person
        path.append(add_new)  # add entry floor to path

    print_result()

    # ________________OUT___________________
    out = []
    for x in inside:
        if x == current_floor:
            left[current_floor].append(x)
            load -= 1
        elif load == 5 or x < current_floor:
            continue
    inside = [x for x in inside if x != current_floor]

    # _____________________IN__________________________
    for x in outside[current_floor]:
        if load < 5: #and x > current_floor:                                  # incorrect condition, direction only up
            inside.append(x)
            load += 1
            out.append(x)
            path.pop(0)                                                     #pop path[0] only if we add a new person
    outside[current_floor] = [x for x in outside[current_floor] if x not in out]

    print_result()

    # __________________MOVEMENT______________

    if len(inside) > 0 and max(inside) > current_floor:
        current_floor += 1
        direction=1
    elif len(inside) > 0 and min(inside) < current_floor:
        current_floor -= 1
        direction=0

    #when someone inside, its simple.
    elif len(inside)==0 and len(path)>0:
        if path[0]>current_floor:
            current_floor+=1
            direction=0
        elif path[0]<current_floor:
            current_floor-=1
            direction=0

    print_result()
    i += 1

#still only moves up
#not sure how last set of condition works when path is empty
#when new person is added, pop path(0)
#one person per iter, so path[0] will always be the fresh one
#maybe add >1ppl add per iter