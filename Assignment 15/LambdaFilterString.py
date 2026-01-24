str = lambda String : len(String) > 5

def main():
    Data = input("Enter a String :").split()
    
    FData = list(filter(str,Data))
    print("String with length greater than 5 :",FData)

 
if __name__ == "__main__":
    main()