Num = int(input())

Rev = 0
while Num > 0:
    Digit = Num % 10
    Rev = Rev * 10 + Digit
    Num //=10
print(Rev)