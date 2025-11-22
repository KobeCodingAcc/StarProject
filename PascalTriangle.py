
rows = int(input("Enter how many rows for pascal triangle"))

for i in range(rows):
    num = 1
    for r in range(rows - i):
        print(" ", end = "")


    for z in range(i+ 1):
        print(num, end = " ")
        num = num * (i - z) // (z+ 1)

    print()




