Num1 = int(input("Enter First Number :"))
Num2 = int(input("Enter Second Number :"))

min = lambda Num1,Num2 :Num1 if Num1 < Num2 else Num2
print("Min Number is :",min(Num1,Num2))