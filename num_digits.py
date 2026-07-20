num = int(input("Please enter the number in range (0-999):\n"))
while num < 0:
    num = int(input("Please enter a valid integer between 0-999:\n"))

if num >= 100:
    print(f"The number {num} is a three digit number!")

elif num >= 10:
    print(f"The number {num} is a two digit number!")

else:
    print(f"The number {num} is a single digit number!")
