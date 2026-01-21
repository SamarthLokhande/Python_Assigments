Num = int(input())
Sum = 0

for i in range(1,Num):
    if Num % i == 0:
        Sum = Sum + i

if Sum ==Num:
    print("Perfect Number")
else:
    print("Not Perfect Number")