A = list(map(int, input(" Enter array: ").split()))
mx = A[0]
mn = A[0]
for i in range(1, len(A)):
    if A[i] > mx:
        mx = A[i]
    if A[i] < mn:
        mn = A[i]
print("Max:", mx, "Min:", mn)
