try:
    n = int(input("enter a number: "))
except ValueError:
    print("Please enter a valid integer.")
else:
    if n % 2 == 0:
        print(f"{n} is an even number.")
    else:
        print(f"{n} is an odd number.")

        


