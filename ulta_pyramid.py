num = 4

for i in range(0, num):
    for j in range(0, num + 1):
        print("*", end=" ")
    for j in range(0, i):
        print(end=" ")
    print()
