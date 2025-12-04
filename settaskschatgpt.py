A = {1, 8, 67, 16, 4}
A.update([24, 8, 32])
for x in [32, 24]:
    A.discard(x)
B = set()
print(A)

counter = 1
while counter < 6:
    num = int(input("Please enter a number to put into the second set: "))
    B.update([num])
    if counter == 1:
        print(f"{num} is the {counter}st number in set 2")
    elif counter == 2:
        print(f"{num} is the {counter}nd number in set 2")
    elif counter == 3:
        print(f"{num} is the {counter}rd number in set 2")
    else:
        print(f"{num} is the {counter}th number in set 2")
    counter += 1


uni = A.union(B)
intersec = A.intersection(B)
diff = A.difference(B)
symdif = A.symmetric_difference(B)

print(f"A union B is {uni}")
print(f"A intersection B is {intersec}")
print(f"The difference between sets A and B is {diff}")
print(f"The symmetrical difference betweeen sets A and B is {symdif}")

