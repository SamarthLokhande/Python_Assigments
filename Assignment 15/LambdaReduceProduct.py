from functools import reduce
Product = lambda Num1,Num2 : Num1 * Num2

def main():
    Data = list(map(int ,input("Enter Numbers :").split()))
    
    RData = reduce(Product,Data)
    print("Square of list is :",RData)

 
if __name__ == "__main__":
    main()