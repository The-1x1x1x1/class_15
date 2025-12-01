def add(p,q):
    return p+q

def subtract(p,q):
    return p-q

def times(p,q):
    return p*q

def div(p,q):
    return p/q

print("CALCULATOR!!!!!!!!!!!!!!! i think")
print("select operation ig")
print("a.add\nb.subtract\nc.multiply\nd.divide")
choice=input("choose: a/b/c/d: ")

n1=float(input("enter number 1: "))
n2=float(input("enter number 2: "))

if choice=="a":
    print("addition result: ",add(n1,n2))
elif choice=="b":
    print("subtration result: ",subtract(n1,n2))
elif choice=="c":
    print("multiplication result: ",times(n1,n2))
elif choice=="d":
    print("division result: ",div(n1,n2))
else:
    print("invalid input bro")

