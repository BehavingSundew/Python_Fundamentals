import math

x = int(input("Please enter the value of x:\n"))
y = int(input("Please enter the value of y:\n"))

if y < 0:
    sign = -1
else:
    sign = 1

y = int(math.fabs(y))

result = 0
for i in range (y):
    result += x

result = result*sign

print (f"x*y = {result}")
