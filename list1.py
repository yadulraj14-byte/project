
l=[4,6,8,9]

l.append(0)
print(l)

l.insert(0,5)
print(l)

l.remove(4)
print(l)

del l[0]
print(l)

print(l.index(8))

mylist=[1,2,3]
print(mylist)
#Access item by index
print(mylist[1])
#Add item
mylist.append(4)
print(mylist)
#Insert item at specific index
mylist.insert(1,10)
print(mylist)
#Remove item by value
mylist.remove(10)
print(mylist)
#Delete item by index
del mylist[0]
print(mylist)
#Update item
mylist[2]=10
print(mylist)
#Extend list with another list
mylist.extend([5,6])
print(mylist)

a=[9,8,7]
b=[6,5,4]
a.extend(b)
print(a)
#Clear all items from the list
mylis=[1,2,3,4,5]
mylis.clear()
print(mylis)

#Find maximum value
list2=[1,2,3,5,4,5]
print(max(list2))
#Find minimum value
print(min(list2))
#Find sum of all values
print(sum(list2))
#Find length of list
print(len(list2))
#Sort list(returns a new list)
print(sorted(list2))
#Reverse list(returns a new list)
print(list2[::-1])
#Slice list (returns a new list)
print(list2[1:3])
#Find index of item
print(list2.index(5))
#Count occurrences of item
print(list2.count(5))
#Concatenate lists
print(list2+mylist)
#Repeat list
print(list2*2)
#Remove and return last item
print(list2.pop())



li=[5,3,6,7,8,9,10]
#Sort list in ascending order
li.sort()
print(li)
#Reverse sort
li.sort(reverse=True)
print(li)




# Create a list of three fruits: apple, banana, mango.
fruits=["apple","banana","mango"]
print(fruits)
# Print the second item in the list.
print(fruits[1])
# Change the first item to "orange".
fruits.insert(0,"orange")
print(fruits)

# Add a new item "grape" to the end of the list.
fruits.append("grape")
print(fruits)
# Insert "kiwi" at the second position.
fruits.insert(1,"kiwi")
print(fruits)
# Remove "banana" from the list.
fruits.remove("banana")
print(fruits)
# Delete the third item using its index.
del fruits[2]
print(fruits)
# Print the number of items in the list.
print(len(fruits))
# Combine two lists: [1, 2] and [3, 4].
li_1=[1,2,5,6,3]
li_2=[3,4]
print(li_1+li_2)
# Print the last item using negative index.
print(fruits[-1])
# Sort a list of numbers in ascending order.
li_1.sort()
print(li_1)
# Create a list of five numbers and print it.
ab=[1,2,3,4,5]
print(ab)
# Access and print the third element of a list.
print(ab[2])
# Change the second value in a list to a new number.
ab.insert(1,11)
print(ab)
# Add a number to the end of a list.
ab.append(6)
print(ab)
# Insert a value at the beginning of a list.
ab.insert(0,12)
print(ab)
# Remove the last item from a list.
ab.remove(1)
print(ab)
l=[1,2,3]