#---------------------------------task_02

print()

#_____APPEND

fruits = ["apple", "banana"]
fruits.append("mango")
print(fruits)

friends = ["arpit","abhishek"]
friends.append("shritej")
print(friends)

print()

#_____CREAR

fruits = ["apple", "banana", "mango"]
fruits.clear()
print(fruits)

friends = ["arpit","abhishek","shritej"]
friends.clear()
print(friends)

print()

#_____INSERT

fruits = ["apple", "banana"]
fruits.insert(1,"orange")
print(fruits)

friends = ["arpit","abhishek","shritej"]
friends.insert(1,"tanu")
print(friends)


print()

#_____EXTEND

fruits = ["apple", "banana"]
fruits.extend(["mango", "grapes"])
print(fruits)

friends = ["arpit","abhishek"]
friends.extend(["tanu","shritej"])
print(friends)

print()

#_____REMOVE

fruits = ["apple", "banana", "mango"]
fruits.remove("banana")
print(fruits)

friends = ["arpit","abhishek","shritej"]
friends.remove("shritej")
print(friends)

print()

#_____POP

fruits = ["apple", "banana", "mango"]
fruits.pop()
print(fruits)

friends = ["arpit","abhishek","shritej"]
friends.pop()
print(friends)

print()

#_____INDEX

nums = [10, 20, 30]
print(nums.index(20))

nums = [10, 40,1,67,9,20, 30]
print(nums.index(20))

print()

#_____COUNT

nums = [1, 2, 2, 3]
print(nums.count(2))

nums = [3, 1, 1, 1, 1, 1, 1, 3]
print(nums.count(1))

print()

#_____SORT

nums = [4, 1, 3, 2]
nums.sort()
print(nums)

nums = [4, 3, 5, 7, 1, 9, 2, 5, 3,  1, 3, 2]
nums.sort()
print(nums)


print()

#_____REVERSE

nums = [1, 6, 3]
nums.reverse()
print(nums)

nums = [15, 33, 5, 4, 22, 2 ]
nums.reverse()
print(nums)



