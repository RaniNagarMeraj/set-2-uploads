n=int(input())
m=int(input())
product=1
for i in range(n+1,m+n+1):
    product*=i
print(product)