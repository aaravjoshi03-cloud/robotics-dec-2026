def computepay(h, r):
    if(h>40):
        x=(40*r) + (h-40)*(1.5)*(r)
    else:
        x=h*r
    return x
    
hrs = input("Enter Hours:")
v=float(hrs)
php=input("Enter per hour pay:")
w=float(php)
p = computepay(v, w)
print("Pay", p)
