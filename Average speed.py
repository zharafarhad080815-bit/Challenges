a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
c=int(input("Enter the third number: "))
d=int(input("Enter the distance in kilometers: "))
total_time = a + b + c
average_speed = d / total_time
print("The average speed is:", average_speed, "km/h")
if average_speed > 60:
    print("The average speed is above the speed limit.")
else:
    print("The average speed is within the speed limit.")