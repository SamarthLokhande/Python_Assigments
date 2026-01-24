Odd = lambda Num : Num % 2 != 0 

def main():
    Data = list(map(int ,input("Enter Number :").split()))
    
    FData = list(filter(Odd,Data))
    print("Odd number in list is :",FData)

 
if __name__ == "__main__":
    main()