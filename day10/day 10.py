fruits = ("Apple", "Mango", "Banana")

print(fruits)

print(fruits[0])
print(fruits[1])
print(fruits[2])
numbers = (10, 20, 30, 40, 50)

print(numbers[-1])
print(numbers[-2])
student = ("Nithin", 20, "Bengaluru")

print(student)
student = ("Nithin", 20, "Bengaluru")

name, age, city = student

print(name)
print(age)
print(city)

colors = ("Red", "Green", "Blue")
a, b, c = colors
print(a)
print(b)
print(c)
fruits = ("Apple", "Mango", "Banana")
temp = list(fruits)
temp[1] = "Grapes"
fruits = tuple(temp)
print(fruits)
student = ("Nithin", 20, "CSE", "Bengaluru")

print("Student Details:", student)

name, age, branch, city = student

print("Name:", name)
print("Age:", age)
print("Branch:", branch)
print("City:", city)

print("Total Details:", len(student))
fruits = {"Apple", "Mango", "Banana"}

fruits.discard("Mango")

print(fruits)
numbers = {10, 20, 30, 40}

numbers.pop()

print(numbers)

set1 = {10, 20, 30}
set2 = {40, 50}

set1.update(set2)

print(set1)
a = {10, 20, 30}
b = {30, 40, 50}

result = a.union(b)

print(result)
a = {1, 2, 3}
b = {3, 4, 5}

print(len(a.union(b)))
a = {10, 20, 30}
b = {20, 30, 40}

result = a.intersection(b)

print(result)
a = {1, 2, 3, 4}
b = {3, 4, 5}

print(a.difference(b))
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a.symmetric_difference(b))
a = {10, 20, 30, 40}
b = {30, 40, 50, 60}

print("Union:", a.union(b))
print("Intersection:", a.intersection(b))
print("Difference:", a.difference(b))
print("Symmetric Difference:", a.symmetric_difference(b))
#Testing automatic push
