n=153
original=n
power=len(str(n))
total=0

while n>0:
    digit=n%10
    total= total+digit**power
    n=n//10
print(total==original)