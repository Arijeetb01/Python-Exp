
n = int(input("enter number"))
i = 1
print("\n")
for i in range(n):
    # print(f"print i - {i}") 
    for j in range(i,n):
        # print(f"print j - {j}") 
        print(" ",end ="")
    for j in range(i+1):
        print("*",end = "")
    for j in range(i):
        print("*",end = "")
    print("")
print("\n")



