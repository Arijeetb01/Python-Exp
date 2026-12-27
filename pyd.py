n = int(input("enter your number "))

# print("Prime numbers are -")
for i in range(1,n+1):
    print(f"i - {i}")
    if i > 1:
        for j in range(2,int(i**0.5)+1):
            print(f"j - {j}")
            if i%j ==0:
                break
        else:
            print(i, end = " ")
            print(" ")
    