Num = int(input())

Temp = Num
Rev = 0

while Num > 0:
    Digit = Num % 10
    Rev = Rev * 10 + Digit
    Num //=10

if Temp == Rev:
    print("Palindrome")
else:
    print("Not Palindrome")