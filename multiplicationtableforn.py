n = int(input("Please enter a natural number: "))
print()
print(f"Multiplication table for {n} up to 10:")
for i in range(1,11):
    num = n*i
    print(f"{n} x {i} = {num}")