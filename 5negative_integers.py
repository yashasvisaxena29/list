A = list(map(int, input("Enter elements of array: ").split()))
print("Negative numbers:")
for x in A:
    if x < 0:
        print(x)