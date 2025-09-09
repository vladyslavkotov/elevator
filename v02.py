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
sleep=2
direction=0 #this should change depending on destination
destination_up=0
destination_down=0
i=0

def display():
    for x in reversed(height):
        if x == current_floor:
            print(f"{x : <3} {str(left[x]) : <25}  {str(inside) : <20} {str(outside[x]) : >20}")
        else:
            print(f"{x : <3} {str(left[x]) : <25}   {str(outside[x]) : >40}")
    print(f'position {current_floor} load {load} direction {direction} destinations {destination_up}/{destination_down}')
    print('_____________________________________', i)
    time.sleep(sleep)
    os.system('cls')

for floor in height:  # for each floor #1,2,3,4
    people = random.randint(2, 3)
    batch = [] # create container for ppl
    for x in range(people):
        floor_range = [y for y in height if y != floor]  # any floor except current floor choice range
        exit = random.choice(floor_range)
        batch.append(exit)
    outside[floor] = batch

display()

while True:
    #get out
    #doesnt change. everybody who wants out on this floor, gets out. no conditions.
    #we can start with get out, if it's empty, no harm

    display()
    #doesnt change direction or destination, no reason to move this anywhere
    for x in inside[:]:
        if x == current_floor:
            left[current_floor].append(x)
            inside.remove(x)
            load -= 1

    display()

    #elevator spawns on random floor
    #if on the same floor some want lower and some want higher, direction is determined on 1st come 1st served

    #this is not for start only. it can happen later on
    #what if it's empty and no one there? how we determine initial direction?
    #assumes this has no direction yet. spawn case
    #if dir==0, it means we do not have any ppl waiting higher or lower. doesnt make sense. if no ppl are left, program is completed
    if load==0:
        if outside[current_floor]:
            inside.append(outside[current_floor][0])
            outside[current_floor].pop(0)
            load+=1
            if inside[0]<current_floor:
                direction=-1
            else:
                direction = 1
        #if inside empty and no ppl on this floor, it doesnt understand where to go
        else:
            if direction==1 and destination_down<current_floor:
                direction=-1
            elif direction==-1 and destination_up>current_floor:
                direction=1

    #after direction is determined, we let or not let ppl out
    #using for instead of calling directly by index gets rid of indexerror if no one is there.
    #if load>0 we already know where we are going. all that's left is not to miss ppl who want in the same dir
    if load>0 and outside[current_floor]:
        # this piece looks fine
        for x in outside[current_floor][:]:
            if direction == 1 and load<max_load:
                if x > current_floor:
                    inside.append(x)
                    outside[current_floor].remove(x)
                    load += 1
            elif direction==-1 and load<max_load:
                if x < current_floor:
                    inside.append(x)
                    outside[current_floor].remove(x)
                    load += 1

    display()

    non_empty_floors=[x for x,y in outside.items() if y]
    #after ppl who got in, who was left?
    destination_up=max(non_empty_floors+inside)
    destination_down = min(non_empty_floors+inside)

    #we should not use 1 and 10 bc it would involve unnecessary moves. destination vars will never exceed num of floors

    if direction == 1 and current_floor<destination_up:
        current_floor += 1
    elif direction == -1 and current_floor>destination_down:
        current_floor -= 1



