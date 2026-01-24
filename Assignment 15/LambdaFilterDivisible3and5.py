Div = lambda Num : Num % 3 ==0 and Num % 5 == 0

def main():
    Data = list(map(int ,input("Enter Number :").split()))
    
    FData = list(filter(Div,Data))
    print("Even number in list is :",FData)

 
if __name__ == "__main__":
    main()