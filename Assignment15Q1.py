Square = lambda No : (No * No)

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value1 = int(input("Enter element : "))
        Data.append(Value1)
        
    print("Input Data : ", Data)

    MData = list(map(Square, Data))
    print("Data after map : ", MData)

if __name__ == "__main__":
    main()