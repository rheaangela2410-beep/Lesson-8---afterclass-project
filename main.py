base = int(input("Enter the base number: "))
n = int(input("Enter how many powers you want to calculate: "))
print("\nPowers of", base, "are:")
for i in range(1, n + 1):
    result = base ** i
    print(base, "^", i, "=", result)