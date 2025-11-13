A = list(map(int, input(" Enter a array: ").split()))
B = []
for i in range(len(A)):
    B.append(A[i] * A[i] * A[i])
print("Cubes:", B)