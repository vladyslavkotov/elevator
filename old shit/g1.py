class Passenger:
    def __init__(self, id, entry, exit):
        self.id = id
        self.entry = entry
        self.exit = exit

    def set_id(self, id):
        self.id = id

    def set_exit(self, exit):
        self.exit = exit

    def set_order(self, order):
        self.order = order

    def get_id(self):
        return self.id

    def get_exit(self):
        return self.exit

    def get_order(self):
        return self.order
import string,os,time,random

i = 0
top_floor = 10
height = range(1, top_floor + 1)
inside = {}
load = len(inside)
max_load = 5
direction = 0
# 0=doesnt move, 1=up, -1=down
object_container = {x: {} for x in reversed(height)}
outside = {x: {} for x in reversed(height)}
left = {x: {} for x in reversed(height)}  # create empty list for each floor
path = []
pos = 1
turn_point_up = 0
turn_point_down = 0
wait = 0.5
os.system('cls')
letters = string.ascii_lowercase

for floor in height: #for each floor #1,2,3,4
    people = random.randint(0, 5)
    batch_outside = {}
    batch_container = []
    # create container for ppl
    for x in range(people):
        # range(n) start with 0, so while it end with len+1, it returns n items. no +1 here
        floor_range = [y for y in height if y != floor]  # any floor except current floor choice range
        exit_range = random.sample(floor_range, 1)  # list, exit floor range for each
        exit = exit_range[0]
        id = ''.join(random.choice(letters) for m in range(2)) #do we need to add entry floor number to ID and check if ID unique?
        p = Passenger(id, floor, exit) #create instance
        batch_outside[p.id]=p.exit
        batch_container.append((p))
    outside[floor] = batch_outside
    object_container[floor] = batch_container
for x in reversed(height):
    if x == pos:
        print(x, left[x], '++++', inside, '++++', outside[x])
    else:
        print(x, left[x], '++++', '    ', '++++', outside[x])
print(f'pos {pos} load {load} direction {direction}')
print('____________________________________', i)
time.sleep(wait)
os.system('cls')
#OUT
#doesnt change in either direction. if there are ppl inside who want out - they get out
for x in inside: #iterating thru keys
    # when we add IDs, inside is now a dict
    if inside.get(x) == pos: #get value by key
        left[pos][]
        load -= 1
        inside.pop(x)
# applies at all times, no limitations on how many people can get out. large loop scope
for x in reversed(height):
    if x == pos:
        print(x, left[x], '++++', inside, '++++', outside[x])
    else:
        print(x, left[x], '++++', '    ', '++++', outside[x])
print(f'pos {pos} load {load} direction {direction}')
print('____________________________________', i)
#===========================================================================================================


