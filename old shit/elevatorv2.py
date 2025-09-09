import string
import time
import os
import random

class Passenger:
    def __init__(self,id,entry,exit,order):
        self.id=id
        self.entry=entry
        self.exit=exit
        self.order=order

top_floor = 10
height = range(1, top_floor + 1)
max_ppl = 5
inside = []
load = len(inside)
letters = string.ascii_lowercase
outside = {x: [] for x in reversed(height)} #create empty list for each floor
left = {x: [] for x in reversed(height)}
path = []
current_floor = random.randint(1, top_floor)

i=0
while i<20:
    wait_spacer = random.randint(5, 20) #new yes/no signal each iter
    if wait_spacer == 8:
        floor = [y for y in height if y != current_floor]  # dest floor != current floor choice range
        add_new = random.randint(1, top_floor) #person may appear on the same floor==current_floor
        if len(outside[add_new]) < 5: #if < 5 ppl on this floor
            id = ''.join(random.choice(letters) for m in range(2))  # id for each
            entry=add_new
            exit_range = random.sample(floor, 1)
            exit=exit_range[0] # exit floor for each, exit floor !=entry floor
            direction=0
            if exit>current_floor:
                direction=1
            elif exit<current_floor:
                direction=0
            p=Passenger(id,entry,exit,direction) #create a person on each loop, but keep as a container only
            outside[add_new].append(exit) #add only destination


    for x in reversed(height):  # just printing
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'position {current_floor} load {load} path {path}')
    print('_____________________________________________')
    i+=1
