A = list(map(int, input(" Enter array: ").split()))
B = int(input("Enter element to search: "))
found = 0
for i in range(len(A)):
    if A[i] == B:
        found = 1
        break
print(found)
