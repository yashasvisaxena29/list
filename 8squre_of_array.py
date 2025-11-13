A = list(map(int, input(" Enter array: ").split()))
B = []
for i in range(len(A)):
    B.append(A[i] * A[i])
print("Squares:", B)
