
# Cognifyz Internship - Task 2
# Number Patterns

def number_pyramid(rows):
    print("\nNumber Pyramid Pattern:")
    
    for i in range(1, rows + 1):
        for j in range(rows - i):
            print(" ", end="")
        
        for j in range(1, 2 * i):
            print(j, end="")
        
        print()


def increasing_pattern(rows):
    print("\nIncreasing Number Pattern:")
    
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end="")
        
        print()


def repeated_number_pattern(rows):
    print("\nRepeated Number Pattern:")
    
    for i in range(1, rows + 1):
        for j in range(i):
            print(i, end="")
        
        print()


print("===== NUMBER PATTERNS =====")

while True:
    try:
        rows = int(input("Enter number of rows (1-9): "))

        if 1 <= rows <= 9:
            break
        else:
            print("Please enter a number between 1 and 9.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

number_pyramid(rows)
increasing_pattern(rows)
repeated_number_pattern(rows)

print("\nThank you for using Number Patterns!")
