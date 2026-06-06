my_tuple=(10,55,25,10,55,10,26,10,55,10,99,10,22,10,33,10,554,445,10)

search=10

indices=[]

for index,value in enumerate(my_tuple):
    if value==search:
        indices.append(index)
print(f"The value {search} is excist in {indices}")