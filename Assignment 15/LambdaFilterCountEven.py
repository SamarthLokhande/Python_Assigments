Even = lambda Num : Num % 2 ==0 

def main():
    Data = list(map(int ,input("Enter Number :").split()))
    
    FData = len(list(filter(Even,Data)))
    print("Even number in list is :",FData)

 
if __name__ == "__main__":
    main()