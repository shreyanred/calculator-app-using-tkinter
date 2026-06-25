a = int(input("Enter starting table: "))
b = int(input("Enter ending table: "))

for j in range(1, 11):
    for i in range(a, b+1):
        print(f"\t{i} x {j} = {i*j}", end="\t")
    print("\n")