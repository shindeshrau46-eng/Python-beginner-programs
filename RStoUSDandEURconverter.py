rs=float(input("enter the amount:"))
op=input("what you want to convert it into?(USD or EUR):")
USD=(rs*90)
EUR=(rs*105)
if op=="USD":
    print("converted to USD:",USD)
elif op=="EUR":
    print("converted to EUR:",EUR)
else:
    print("invalid input")