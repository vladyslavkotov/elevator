import string, os, time, random

def printt():
    for x in reversed(height):
        if x == pos:
            print(x, left[x], '++++', inside, '++++', outside[x])
        else:
            print(x, left[x], '++++', '    ', '++++', outside[x])
    print(f'pos {pos} load {load} dir {dir} turn point {turn_point} ')
    print('____________________________________', i)
    time.sleep(wait)
    os.system('cls')

wait = 2
i = 0
top_floor = 10
height = range(1, top_floor + 1)
inside = []
load = len(inside)
max_load = 5
dir = 1  # 0=doesnt move, 1=up, -1=down
outside = {x: [] for x in reversed(height)}
left = {x: [] for x in reversed(height)}  # create empty list for each floor
path = []
pos = 1
turn_point = 0
turn_point_down = 0 #not sure if need this

os.system('cls')
letters = string.ascii_lowercase

# ===========================================================================================
for floor in height:  # for each floor #1,2,3,4
    people = random.randint(5, 10)
    batch = [] # create container for ppl
    for x in range(people): # range(n) start with 0, so while it end with len+1, it returns n items. no +1 here
        floor_range = [y for y in height if y != floor]  # any floor except current floor choice range
        exit_range = random.sample(floor_range, 1)  # list, exit floor range for each
        exit = exit_range[0]
        id = ''.join(random.choice(letters) for m in range(2))  # do we need to add entry floor number to ID and check if ID unique?
        batch.append(exit)
    outside[floor] = batch
    # ===========================================================================================
printt()
# ===========================================================================================

while pos<=top_floor:
    printt()
    # OUT===========================================================================================
    for x in inside:
        if x == pos:
            left[pos].append(x)
            load -= 1
            inside.remove(x)
            inside.insert(0, '%')
    inside=[x for x in inside if x !='%']
    # ===========================================================================================
    printt()
    if pos==turn_point:
        dir=0

    #IN ===========================================================================================
    for x in outside[pos]:
        if dir == 1 or dir==0:
            if x > pos and load < max_load:
                inside.append(x)
                load += 1
                outside[pos].insert(0,'%')
                outside[pos].remove(x)

        elif dir == -1 or dir==0:
            if x < pos and load < max_load:
                inside.append(x)
                load += 1
                outside[pos].insert(0,'%')
                outside[pos].remove(x)
            #if we call turn point here, min and max will raise error from empty list
    outside[pos]=[x for x in outside[pos] if x !='%']
    # ===========================================================================================
    printt()
    # ===========================================================================================
    #MOVEMENT DECISION TREE
    if pos==turn_point:
        dir=0

    if dir==1 and inside:
        turn_point=max(inside)
        if pos<turn_point:
            pos += 1
    elif dir==-1 and inside:
        turn_point = min(inside)
        if pos>turn_point:
            pos -= 1

    #everyone in, everyone out. if on current floor ppl are dispatched, determine where it should move next
    if dir==1 and not inside and pos<top_floor: #if inside is empty and going up. we can remove last condition later
        #on last floor ppl only want to go down while dir=1. so while we do not change dir, no one will enter anyway
        for x in outside[pos:]: #iter thru outside dict keys above current floor.  at last floor it will raise error - impossible index
            if bool(x.get()) is True: #if 1st list by this key is not empty - that's where lift is going.
                turn_point=x
                break #dont need to reassign turn point because

    elif dir==-1 and not inside and pos>1:
        for x in outside[:pos]: #iter thru lists with ppl below pos. at last floor it will raise error - impossible index
            if bool(x.get()) is True:
                turn_point=x
                break

    # ===========================================================================================
    #now, change direction
     #check this condition after everyone went out

    # ===========================================================================================


    # ===========================================================================================


