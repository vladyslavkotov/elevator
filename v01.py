import time,os,random

os.system('cls')

top_floor = 10
height = range(1, top_floor + 1)
max_load = 5
inside = []
load = len(inside)
outside = {x: [] for x in reversed(height)}  # create empty list for each floor
left = {x: [] for x in reversed(height)}


current_floor = random.randint(1, top_floor)
sleep=1.3
direction=0 #this should change depending on destination
destination=0
i=0

def display():
    for x in reversed(height):
        if x == current_floor:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'position {current_floor} load {load} direction {direction} destination {destination}')
    print('_____________________________________', i)
    time.sleep(sleep)
    os.system('cls')

for floor in height:  # for each floor #1,2,3,4
    people = random.randint(2, 3)
    batch = [] # create container for ppl
    for x in range(people): # range(n) start with 0, so while it end with len+1, it returns n items. no +1 here
        floor_range = [y for y in height if y != floor]  # any floor except current floor choice range
        exit_range = random.sample(floor_range, 1)  # list, exit floor range for each
        exit = exit_range[0]
        batch.append(exit)
    outside[floor] = batch

display()

while True:
    #get out
    #doesnt change. everybody who wants out on this floor, gets out. no conditions.
    #we can start with get out, if it's empty, no harm

    display()

    for x in inside[:]:
        if x == current_floor:
            left[current_floor].append(x)
            inside.remove(x)
            load -= 1

    display()

    #elevator spawns on random floor
    #if on the same floor some want lower and some want higher, direction is determined on 1st come 1st served

    if load==0 and outside[current_floor]:
        inside.append(outside[current_floor][0])
        outside[current_floor].pop(0)
        load+=1
        if inside[0]<current_floor:
            destination=min(inside)
            direction=-1
        else:
            destination=max(inside)
            direction = 1

    #after direction is determined, we let or not let ppl out
    #using for instead of calling directly by index gets rid of indexerror if no one is there.
    for x in outside[current_floor][:]:
        if direction == 1: #if going up
            if load < max_load and x > current_floor:
                inside.append(x)
                outside[current_floor].remove(x)
                load += 1
                destination = max(inside)
        elif direction==-1:
            if load < max_load and x < current_floor:
                inside.append(x)
                outside[current_floor].remove(x)
                load += 1
                destination = min(inside)

    display()

    if direction == 1:
        current_floor += 1
    elif direction == -1:
        current_floor -= 1



# c_max=[]
# c_min=[]
#
# for x,y in outside.items():
#     for m in y:
#         if direction==1:

#
# now what i could not figure out - directions
# after each get in and get out we need to figure out direction
# priority for those who already in
#
# order of the list represents actual order of going in




