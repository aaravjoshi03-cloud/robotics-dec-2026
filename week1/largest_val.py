n = int(input("How many numbers? "))

arr = []
for i in range(n):
    num = int(input("Enter number: "))
    arr.append(num)

max_val = arr[0]
for x in arr:
    if x > max_val:
        max_val = x

print("Largest =", max_val)
