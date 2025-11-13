A = list(map(int, input(": Enter array: ").split()))
print("Odd:", end=" ")
for i in range(len(A)):
    if A[i] % 2 != 0:
        print(A[i], end=" ")
print("Even:", end=" ")
for i in range(len(A)):
    if A[i] % 2 == 0:
        print(A[i], end=" ")
print()
