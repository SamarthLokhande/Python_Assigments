Num1 = int(input("Enter First Number :"))
Num2 = int(input("Enter Second Number :"))
Num3 = int(input("Enter Third Number :"))

Largest = lambda Num1,Num2,Num3 : Num1 if (Num1 >= Num2 and Num1 >= Num3)  else(Num2 if Num2 >= Num3 else Num3)
print("Largest Number is :",Largest(Num1,Num2,Num3))