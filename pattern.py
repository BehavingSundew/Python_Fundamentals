def z_print(size):
    """This function prints the letter z using asterisks.

    size: this variable takes int vales and is used to define the size of the printed z
    """     

    for row in range(size):
        for col in range(size):
            if row == 0 or row == size - 1 or row + col == size - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()

def triangle(size):
    """This function generates a triangle with asterisks.

    size: variable used to define the size of the triangle and takes int values"""

    while size > 0:
        print("* "*size)
        size -= 1

