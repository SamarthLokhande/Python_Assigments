Num = int(input())

Sum = 0

while Num > 0:
    Digit = Num % 10
    Sum = Sum + Digit     
    Num = Num // 10
print(Sum)