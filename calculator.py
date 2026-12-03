a=int(input("enter a num:"))
b=int(input("enter another num:"))
op=input("enter operation(add/sub/multi/div):")
if op=="add":
    print("addition is:",(a+b))
elif op=="sub":
    print("substraction is:",(a-b))
elif op=="multi":
    print("multiplication is:",(a*b))
elif op=="div":
    print("division is:",(a/b))
else:
    print("invalid input")

