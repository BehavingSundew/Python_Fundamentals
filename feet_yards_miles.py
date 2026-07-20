distance = int(input("Please enter the distance to be converted:\n"))
while distance < 0:
    distance = int(input("Please enter a valid distance >= 0:\n"))

unit = str(input("Please enter the unit of measurement (feets, yards or miles):\n"))
while unit != ("feets" or "yards" or "miles"):
    unit = str(input("Please enter one of the given units (feets, yards or miles):\n"))

if (unit == "feets"):
    print(f"{distance} {unit} = ", distance/3, " yards = ", distance/(3*1760), " miles")
elif (unit == "yards"):
    print(f"{distance} {unit} = ", distance*3, " feets = ", distance/1760, " miles")
elif (unit == "miles"):
    print(f"{distance} {unit} = ", distance*1760, " yards = ", distance*1760*3, " feet")
