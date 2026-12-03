initial_bal=10000
while True:
    op=int(input('''what operation you want to perform?
    1)check balance
    2)deposit money
    3)withdraw money
    4)exit
    : '''))

    if op==1:
        print("your available balance is:",initial_bal)
    elif op==2:
        dep=float(input("enter the amt you want to deposit:"))
        initial_bal=dep+initial_bal
        print("now your available balance is :",initial_bal)
    elif op==3:
        wed=float(input("enter the amount you want to withdraw:"))
        initial_bal=initial_bal-wed
        print("now your available balance is:",initial_bal)
    elif op==4:
        print(" ")
        break
    else:
        print("invalid input")

