arr = list()
n = int(input("Enter number of elements: "))
print("Enter elements:")

for i in range(n):
    arr.append(int(input()))

print("Array (dev):")
for x in arr:
    print(x, end=" ")