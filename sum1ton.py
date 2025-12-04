print("This program will calculate the sum of every number from 1 to a desired number, n.")
n = int(input("Please enter your n value: "))

num = 0

for i in range(1, n+1):
    num = (n*(n+1)) // 2
print(f"The sum of all numbers from 1 to n, n being {n}, is {num}")