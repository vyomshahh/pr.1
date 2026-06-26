while True:
    print("      Welcome to Pattern Generator and Number Analyser      ")
    print(''' 
    ''')
    print("Select a choice:")
    print("1. Right Angle Triangle Pattern")
    print("2. Pyramid Pattern")
    print("3. Left Angle Triangle Pattern")
    print("4. Number analyzer and Sum of digits")
    print("5. Exit")
    print(''' 
    ''')
    choice = int(input("Enter your choice: "))
    if choice == 0:
        print("Invalid choice.")
    if choice == 1:
        rows = int(input("Enter the number of rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print("*", end=" ")
            print()
    elif choice == 2:
        rows = int(input("Enter the number of rows: "))
        for i in range(rows):
            for space in range(rows - i - 1):
                print(" ", end=" ")
            for j in range(2 * i + 1):
                print("*", end=" ")
            print()
    elif choice == 3:
        rows = int(input("Enter the number of rows: "))
        for i in range(rows):
            for space in range(rows - i - 1):
                print(" ", end=" ")
            for j in range(i + 1):
                print("*", end=" ")
            print()
    elif choice == 4:
        start=int(input("Enter the starting number: ")) 
        end=int(input("Enter the ending number: "))
        total=0
        for i in range(start, end + 1):
            if i%2==0:
                print(f"{i} is an even number.")
            else:
                print(f"{i} is an odd number.")
            total+=i
        print(f"Sum of all numbers from {start} to {end} is: {total}")
    elif choice == 5:
        print("    THANK YOU!!   ")
        break