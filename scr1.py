# import time,os,random
#
# os.system('cls')
#
# top_floor = 10
# height = range(1, top_floor + 1)
# max_load = 5
# inside = []
# load = len(inside)
# outside = {x: [] for x in reversed(height)}  # create empty list for each floor
# left = {x: [] for x in reversed(height)}
#
# current_floor = random.randint(1, top_floor)
# sleep=1.5
# direction=0 #this should change depending on destination
# destination_inside=0
# i=0
#
# for floor in height:  # for each floor #1,2,3,4
#     people = random.randint(2, 3)
#     batch = [] # create container for ppl
#     for x in range(people):
#         floor_range = [y for y in height if y != floor]  # any floor except current floor choice range
#         exit = random.choice(floor_range)
#         batch.append(exit)
#     outside[floor] = batch
#
# non_empty_floors=[x for x,y in outside.items() if y]
#
# print(non_empty_floors)

names = ['Raj', 'Shivam', 'Shreeya', 'Kartik']
marks = [7, 9, 8, 5]
div = ['A', 'A', 'C', 'B']
id = [21, 52, 27, 38]


# printing values of variables in Aligned manner
for i in range(0, 4):
    print(f"{names[i] : <10}{marks[i] : ^10}{div[i] : ^10}{id[i] : >5}")

    print(f'{x : <20} {left[x] : ^20}  {inside : ^10} {outside[x] : >20}')