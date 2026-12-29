CheckEven = lambda No : (No % 2 == 0)

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value1 = int(input("Enter element : "))
        Data.append(Value1)
        
    print("Input Data : ", Data)

    FData = list(filter(CheckEven, Data))
    Count = len(FData)
    print("Count of even numbers : ", Count)

if __name__ == "__main__":
    main()