def greet(lang):
    if(lang=='S'||'s'):
        print("Español")
    elif(lang=='E'||'e'):
        print("Hello")
    elif(lang=='F'||'f'):
        print("Bonjour")
    elif(lang=='G'||'g'):
        print("Kem cho")
    else:
        print("Invalid")

print("Enter any language out of the given options:")
x=input("E for English/F for French/S for Spanish/G for Gujarati")
greet(x)
