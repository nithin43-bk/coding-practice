def add():
    a=10
    b=20
    c=30
    total=a+b+c
    return total
print("Total:", add())

def multiply():
    a=10
    b=20
    c=30
    total=a*b*c
    return total
def divide():
    a=10
    b=20
    c=30
    total=a/b/c
    return total
print("Total:", add())
print("Product:", multiply())
print("Quotient:", divide())
def greet():
    name = input("Enter your name: ")
    print("Hello,", name)
greet()

def add(a, b):
    print(a + b)

add(10, 20)
add(50, 30)

def student_info(name, age):
    print("Name:", name)
    print("Age:", age)

student_info("Nithin", 20)
def square(num):
    return num * num

answer = square(8)

def addition(num1, num2):
    return num1 + num2

result = addition(10, 20)

print("Addition:", result)

def greet(name="Nithin", age=20):
    print("Hello,", name, "Age:", age)

greet()
greet("Rahul", 30)
def student_info(name, age, course, college):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)
    print("College:", college)

student_info("Nithin", 20, "CSE", "BTI")
def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(age=20, name="Nithin")
name = "Nithin"

def student():
    print(name)

student()
print(name)
def display(*names):
    for name in names:
        print(name)

display("Nithin", "Rahul", "Kiran")

add = lambda a, b: a + b

print(add(10, 20))
def countdown(n):
    if n == 0:
        print("Finished!")
    else:
        print(n)
        countdown(n - 1)

countdown(5)
def addition(a, b):
    return a + b

result = addition(15, 25)
print("Total:", result)
#testing automatic push