from functools import reduce
Add = lambda Num1,Num2 : Num1 + Num2 

def main():
    Data = list(map(int ,input("Enter Number :").split()))
    
    RData = reduce(Add,Data)
    print("Addition in list is :",RData)

 
if __name__ == "__main__":
    main()