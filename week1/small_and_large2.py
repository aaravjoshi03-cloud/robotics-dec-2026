arr=[]
while True:
    text = input("Enter a number: ")
    if text == "done":
        break
    try:
        num=int(text)
    except:
        print("Invalid input")
    arr.append(num)
largest=arr[0]
smallest=arr[0]
for x in arr:
    if(x>largest):
        largest=x
    if x<smallest:
        smallest=x
print("Maximum is", largest)
print("Minimum is", smallest)
