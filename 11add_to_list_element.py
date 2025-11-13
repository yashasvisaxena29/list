A1 = list(map(int, input(" Enter first array: ").split()))
A2 = list(map(int, input("Enter second array: ").split()))
res = []
for i in range(len(A1)):
    res.append(A1[i] + A2[i])
print("Sum List:", res)