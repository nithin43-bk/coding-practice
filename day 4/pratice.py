marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Excellent")

elif marks >= 75:
    print("Very Good")

elif marks >= 50:
    print("Good")

elif marks >= 35:
    print("Pass")

else:
    print("Fail")

    Name = "nithin"
age = 30
is_student = True
print("Name:", Name)
print("Age:", age)
print("Is Student:", is_student)
print(type(Name))
print(type(age))
print(type(is_student))
name = input("Enter your name: ")

maths = int(input("Enter maths marks: "))
science = int(input("Enter science marks: "))
english = int(input("Enter english marks: "))

total = maths + science + english
average = total / 3

print("Student Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)
#Testing automatic push
