my_tuple=("cherry","banaba","lemmon","orange","struberry","watermelon")

filtred_tuple=tuple(value for index,value in enumerate(my_tuple) if index%2==0)


print(f"elements at even indices {filtred_tuple} ")