import sys
from fractions import Fraction

matrix1 = []
matrix2 = []


def create_matrix(matrix):
    '''
    This function creates the matrix by asking for a user input of rows and columns. Then the user inputs what numbers they want in their rows, but there
    has to be a space in between each number to represent a new column. There are a few pieces of code in place that are documented that catch for any error.
    '''

    while True:
        try:                                                                                                                                                                             #allows the user to enter code
            rows = int(input("\nEnter the number of rows: "))
            cols = int(input("Enter the number of columns: "))
            if rows <= 0 or cols <= 0:                                                                                                                                                   #makes sure that the rows and columns are positive integers
                print("\nNumber of rows and columns must be positive integers. Please re-enter")
                continue
            break
        except ValueError:                                                                                                                                                               #checks if the rows and columns are integers
            print("\nPlease enter integers for rows and columns")

    for i in range(rows):
        while True:
            try:                                                                                                                                                                         #allows for the user to enter numbers for the rows
                row_input = input(f"\nEnter elements for row {i + 1} (make sure to put a space to represent the next column in between numbers): ").strip()
                row_elements = list(map(Fraction, row_input.split()))                                                                                                                    #stores the numbers in each row as separate fractions
                if len(row_elements) != cols:                                                                                                                                            #checks to see if the number of columns entered matches the user input to allow for the computer to check the individual numebers
                    print(f"\nIncorrect number of elements for row {i + 1}. It was expected for you to enter {cols} columns, but you input {len(row_elements)}. Please try again.")
                    continue
                matrix.append(row_elements)
                break
            except ValueError:                                                                                                                                                           #if the user does not input numbers
                print("\nPlease enter valid numbers for the elements")
    return matrix

def print_matrix(matrix):
    '''
    Prints the matrix by joining the separate
    '''

    if not matrix:
        print("Empty matrix.")
        return
    for row in matrix:
        print(" ".join(map(str, row)))                                                                                                                                                   #joins the numbers that were previously separated

def add(matrix1, matrix2):
    '''
    Adds the two matrices that the user entered. Checks if the dimensions are the same for both matrices.
    '''
    if len(matrix1) != len(matrix2) or len(matrix1[0]) != len(matrix2[0]):
        raise ValueError("Matrices must have the same dimensions for addition")                                                                                                          #a value error occurs if the dimensions of the matrices that the user enters are not the same for both matrices

    rows = len(matrix1)
    cols = len(matrix1[0])

    result_matrix = [[0 for _ in range(cols)] for _ in range(rows)]                                                                                                                      #creates a blank matrix to prepare for the final result

    for i in range(rows):
        for j in range(cols):
            result_matrix[i][j] = matrix1[i][j] + matrix2[i][j]

    return result_matrix

def subtract(matrix1, matrix2):
    '''
    Subtracts the two matrices the user entered. Also makes sure that the dimensions for both matrices are the same.
    '''

    rows_a = len(matrix1)
    cols_a = len(matrix1[0])
    rows_b = len(matrix2)
    cols_b = len(matrix2[0])

    if rows_a != rows_b or cols_a != cols_b:
        raise ValueError("Matrices must have the same dimensions for subtraction.")                                                                                                      #a value error occurs if the dimensions of the matrices that the user enters are not the same for both matrices

    result_matrix = [[0 for _ in range(cols_a)] for _ in range(rows_a)]                                                                                                                  #creates a blank matrix to prepare for the final result

    for i in range(rows_a):
        for j in range(cols_a):
            result_matrix[i][j] = matrix1[i][j] - matrix2[i][j]

    return result_matrix

def multiply(matrix1, matrix2):
    '''
    Multiplies the two matrices that the user inputs. Makes sure that the number of columns in the first matrix matches the number of rows in the second matrix.
    '''
    rows1 = len(matrix1)
    cols1 = len(matrix1[0])
    rows2 = len(matrix2)
    cols2 = len(matrix2[0])

    if cols1 != rows2:
        raise ValueError("Matrices cannot be multiplied: columns of matrix1 must equal rows of matrix2.")                                                                                #Ensures that the columns of matrix1 = the rows of matrix2

    multiplication = [[0 for _ in range(cols2)] for _ in range(rows1)]

    for i in range(rows1):
        for j in range(cols2):
            for k in range(cols1):
                multiplication[i][j] += matrix1[i][k] * matrix2[k][j]

    return multiplication

def scalar(matrix1, matrix2):
    '''
    Scales one of the matrices that the user inputs. First, this function asks which matrix the user would like to scale. Then, asks what the user would
    like to scale their matrix of choice by and scales it.
    '''
    which_matrix = input("Which matrix would you like to scale (enter either matrix1 or matrix2): ").strip().lower()
    if which_matrix == "matrix1":
        matrix = matrix1
    elif which_matrix == "matrix2":
        matrix = matrix2
    else:                                                                                                                                                                                #Makes sure that the user either enters matrix1 or matrix2
        print("Please type matrix1 or matrix2")
        return None

    while True:
        try:                                                                                                                                                                             #Allows the user to input what they want to scale their matrix by
            scale_number = Fraction(input("What would you like to scale your matrix by? "))
            if scale_number == 0:                                                                                                                                                        #Makes sure that the user does not enter 0 as their scalar
                print("The scalar cannot be zero. Please try again.")
                continue
            break
        except ValueError:                                                                                                                                                               #Ensures that the user enters a valid number
            print("Please enter a valid number for the scalar.")

    result_matrix = [[elem * scale_number for elem in row] for row in matrix]
    print_matrix(result_matrix)
    return result_matrix

def switch_rows(matrix1, matrix2):
    '''
    Switches two rows of the matrix of choice. First, the function asks what matrix the user would like to select. Then, the user chooses the rows that
    they want to switch numbers for.
    '''
    which_matrix = input("Which matrix would you like to switch rows for (enter matrix1 or matrix2): ").lower()
    if which_matrix == "matrix1":
        matrix = matrix1
    elif which_matrix == "matrix2":
        matrix = matrix2
    else:                                                                                                                                                                                #Makes sure the user enters matrix1 or matrix2
        print("Please type matrix1 or matrix2")
        return None
    
    rows = len(matrix)
    while True:
        try:                                                                                                                                                                             #Allows the user to enter the rows they would like to switch
            first_row = int(input(f"Enter first row number to swap (1-{rows}): ")) - 1
            second_row = int(input(f"Enter second row number to swap (1-{rows}): ")) - 1
            if not (0 <= first_row < rows and 0 <= second_row < rows):                                                                                                                   #If the rows that the user entered are not in the matrix
                print("Row numbers out of range. Try again.")
                continue
            break
        except ValueError:                                                                                                                                                               #Ensures that the user enters integers for the rows
            print("Please enter integers for the rows")

    matrix[first_row], matrix[second_row] = matrix[second_row], matrix[first_row]

    print("\nThe matrix after swapping rows is:")
    print_matrix(matrix)

    return matrix

def main(matrix1, matrix2):
    '''
    This is the main function for the matrix calculator. It combines all of the other functions and allows the user to select what they would like to do
    with their matrix. First the user must create their two matrices. Then, the user selects what they would like to do with their matrices (or matrix).
    '''
    
    print("Welcome to the Matrix Calculator!\n")
    
    create_matrix(matrix1)
    print("\nYour first matrix is:")
    print_matrix(matrix1)

    create_matrix(matrix2)
    print("\nYour second matrix is:")
    print_matrix(matrix2)

    while True:
        option = input("\nWould you like to: \n"
        "1. Add \n" 
        "2. Subtract \n"
        "3. Multiply \n"
        "4. Scale a matrix \n"
        "5. Switch rows \n"
        "6. Stop the program \n "
        "Choice: ").strip().lower()

        try:                                                                                                                                                                             #Allows the user to enter which function that want
            if option == "1":
                result = add(matrix1, matrix2)
                print("\nResult of addition:")
                print_matrix(result)

            elif option == "2":
                result = subtract(matrix1, matrix2)
                print("\nResult of subtraction:")
                print_matrix(result)

            elif option == "3":
                result = multiply(matrix1, matrix2)
                print("\nResult of multiplication:")
                print_matrix(result)

            elif option == "4":
                scalar(matrix1, matrix2)
            
            elif option == "5":
                switch_rows(matrix1, matrix2)

            elif option == "6":
                sys.exit()

            else:
                print("Please enter a number 1-6")

        except ValueError as e:                                                                                                                                                          #This catches the ValueError so that it does not blow up in the user's face
            print("Error:", e)

main(matrix1, matrix2)