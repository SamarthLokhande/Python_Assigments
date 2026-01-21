Num = int(input())

Count = 0
while Num > 0:
    Count = Count + 1
    Num //= 10
print(Count)