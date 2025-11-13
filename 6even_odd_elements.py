A = list(map(int, input("Enter elements of array: ").split()))
even = sum(1 for x in A if x % 2 == 0)
odd = sum(1 for x in A if x % 2 != 0)
print("Absolute Difference:", abs(even - odd))