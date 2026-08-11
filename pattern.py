def z_print(size):
    """
    This function prints the letter z using asterisks.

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
    """
    This function generates a triangle with asterisks.

    size: variable used to define the size of the triangle and takes int values
    """

    while size > 0:
        print("* "*size)
        size -= 1

def alt_squares(size):
    """
    This function generates two square shapes designed from a larger square.

    size: variable used to define the size of the larger square; takes int values
    """

    for row in range(size):
        for col in range(size):
            if (row > (size-1)/2) ^ (col > (size-1)/2):
                print("*", end='')
            else:
                print(" ", end='')
        print()

def diamond(size):
    """
    This function generates a diamond shape made from the absence of asterisks inside a square of the given size.
    """

    # Determine the center bounds
    if size % 2 == 0:
        mid_low = (size // 2) - 1
        mid_high = size // 2
        # Distance budget allowed inside the empty diamond space
        max_dist = (size // 2) - 2  
    else:
        mid_low = mid_high = size // 2
        max_dist = (size // 2) - 1

    for row in range(size):
        for col in range(size):
            # Frame check: Outer perimeter is ALWAYS an asterisk
            if row == 0 or row == size - 1 or col == 0 or col == size - 1:
                print("*", end="")
            else:
                # Row distance to closest center point
                if row <= mid_low:
                    r_dist = mid_low - row
                else:
                    r_dist = row - mid_high
                
                # Column distance to closest center point
                if col <= mid_low:
                    c_dist = mid_low - col
                else:
                    c_dist = col - mid_high
            
                # If within the inner space budget, print space; else asterisk
                if (r_dist + c_dist) <= max_dist:
                    print(" ", end="")
                else:
                    print("*", end="")
        print()

diamond(10)
