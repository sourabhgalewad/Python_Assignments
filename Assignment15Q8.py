CheckDivisible = lambda No : ((No % 3 == 0) and (No % 5 == 0))

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value1 = int(input("Enter element : "))
        Data.append(Value1)
        
    print("Input Data : ", Data)

    FData = list(filter(CheckDivisible, Data))
    print("Data after filter : ", FData)

if __name__ == "__main__":
    main()