n=int(input("Enter number of elements:"))
arr=[]
for i in range(n):
    num=input("Enter element:")
    arr.append(num)
smallest=arr[0]
largest=arr[0]
for x in arr:
    if(x<smallest):
        smallest=x
for x in arr:
    if(x>largest):
        largest=x
print("Smallest elements is", smallest)
print("Largest element is", largest)
