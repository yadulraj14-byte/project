my_tuple=(1,2,3,4,3)
print(my_tuple)
my_tuple1=(9,2,3,4,5)
#Access item
item = my_tuple[1]
print(item)

#Count item
count1 = my_tuple.count(3)
print(count1)

#Find index of item
index = my_tuple.index(3)
print(index)

#Concatenate tuple

new_tuple = my_tuple + my_tuple1
print(new_tuple)

#Convert to list to modify
temp_list = list(my_tuple)

temp_list.append(6)
my_tuple=tuple(temp_list)
print(my_tuple)

tuple1= (2,6,3,3)
print(min(tuple1))

print(max(tuple1))

print(sum(tuple1))

print(len(tuple1))

print(sorted(tuple1))

print(tuple1[::-1])

print(tuple1[1:3])

#How can you get the first item in a tuple?
print(tuple1[0])

# How do you get the last item in a tuple?
print(tuple1[-1])
# How can you count how many times a value appears in a tuple?
print(tuple1.count(3))
# How can you find the position of a specific value in a tuple?
print(tuple1.index(2))
# What will happen if you try to find the position of a value that is not in the tuple?
# print(tuple1.index(7))
# How do you change a tuple into a list?
new_list = list(tuple1)
print(new_list)
# Can you change the value of an item in a tuple after creating it?
new_list.insert(0,10)
tuple1=tuple(new_list)
print(tuple1)
# How do you join two tuples together?
new = tuple1 + my_tuple
print(new)