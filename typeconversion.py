n=input("enter a number:")
op=input("you want to convert the num in?(int,float,string)")
if op=='int':
    print("converted")
    n=int(n)
    print(type(n),n)
elif op=='float':
    print("converted")
    n=float(n)
    print(type(n),n)
elif op=='string':
    print("converted")
    n=str(n)
    print(type(n),n)
else:
    print("invalid input")