Square = lambda Num : Num * Num

def main():
    Data = list(map(int ,input("Enter Numbers :").split()))
    
    MData = list(map(Square,Data))
    print("Square of list is :",MData)

 
if __name__ == "__main__":
    main()