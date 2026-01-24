Num1 = int(input("Enter First Number :"))
Num2 = int(input("Enter Second Number :"))

max = lambda Num1,Num2 :Num1 if Num1 > Num2 else Num2
print("Maximum Number is :",max(Num1,Num2))