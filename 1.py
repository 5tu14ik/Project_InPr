# 1 задание

numbers = [1, 3, 2, 5, 4]
numbers.sort()
print(numbers)

# 2 задание

numbers = [1, 3, 2, 5, 4]
numbers.append(1)
numbers.insert(0, 0)
numbers.insert(3, 4)
print(numbers)

# 3 задание

numbers = [1, 3, 2, 5, 4]
numbers.pop(0)
numbers.remove(4)
del numbers[1]
print(numbers)

# 4 заданиие

numbers = [1, 3, 9, 2, 5, 4, 2, 2]
index_9 = numbers.index(9)
count_2 = numbers.count(2)
abc_copy = numbers.copy()

print(numbers)
print(index_9)
print(count_2)
print(abc_copy)

# 5 задание

numbers = [1, 3, 2, 5, 4, 9, 2, 2]
numbers.reverse()
print(numbers)

# 6 задание

numbers = [1, 3, 2, 5, 4, 9, 2, 2]
numbers.clear()
print(numbers)