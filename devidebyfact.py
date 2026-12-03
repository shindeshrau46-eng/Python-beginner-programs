n=int(input("enter a num:"))
fact=1

sum=0

for i in range(1,n+1):
    fact=fact*i
    
    series=i/fact
    sum=sum+series
print(sum)

