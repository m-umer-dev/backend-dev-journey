a = int(input("Enter Number A: "))
b = int(input("Enter Number B: "))
print(a+b)

length = int(input("Enter Length: "))
width = int(input("Enter Width: "))
print(length * width)

celsius = float(input("Enter Temperature(Celsius)"))
fahrenheit = (celsius * 9/5) + 32
print(fahrenheit)

sum = 0
for i in range(1,6):
    sum += int(input(f"Enter Number {i}: "))

print(sum/5)

principal = 1000
rate = 0.05
time = 3

interest = principal * rate * time
total_amount = principal + interest

print(interest)
print(total_amount)

total_seconds = int(input("Enter Total Seconds: "))

hours = total_seconds // 3600
remaining = total_seconds % 3600

minutes = remaining // 60
seconds = remaining % 60

print(hours)
print(minutes)
print(seconds)

number = int(input(f"Enter Number : "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else :
    print("Zero")

number = int(input(f"Enter Number : "))
if number % 2 == 0:
    print("Even")
else :
    print("Odd")

a = 10
b = 20
temp = a
a = b
b = temp
print(a,b)

num = 0
max = 0
for i in range(3):
    num = int(input("Enter Number: "))
    if num > max:
        max = num

print(max)

student_name = input("Enter Student Name: ")
obtained_marks = 0
for i in range(1,6):
    obtained_marks += int(input(f"Enter marks for subject {i}: "))

percentage = (obtained_marks / 500) * 100
result = ''
grade = ''
if percentage >= 40:
    result = "PASS"

if percentage >= 80 and percentage <= 100:
    grade = "A"
elif percentage >= 70 and percentage <= 79:
    grade = "B"
elif percentage >= 60 and percentage <= 69:
    grade = "C"
elif percentage >= 50 and percentage <= 59:
    grade = "D"
elif percentage >= 40 and percentage <= 49:
    grade = "E"
else :
    grade = "F"


print("Student Name:",student_name)
print("Total Marks:", obtained_marks)
print("Percentage",percentage,"%")
print("Result: ",result)
print("Grade: ",grade)