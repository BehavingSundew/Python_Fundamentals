perimeter = int(input("Please enter the perimeter of the square:\n"))

while (perimeter) <= 0:
    perimeter = int(input("Please enter a valid perimeter:\n"))


side = perimeter/4
print(f"The side of the given square is {side}.")
