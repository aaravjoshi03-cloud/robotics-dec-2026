num=0
tot=0
n=0
while True:
    text=input("Enter number:")
    if(text=='done'):
        break
    num=int(text)
    tot=tot+num
    n=n+1
print("Done")
print("Total no. of numbers entered:", n)
print("Total of all elements:", tot)
print("Average:", tot/n)
