from functools import reduce
Max = lambda Num1,Num2 : Num1 if Num1 >= Num2 else Num2 

def main():
    Data = list(map(int ,input("Enter Number :").split()))
    
    RData = reduce(Max,Data)
    print("Maximum num in list is :",RData)

 
if __name__ == "__main__":
    main()