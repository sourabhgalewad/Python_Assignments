CheckLength = lambda Str : (len(Str) > 5)

def main():
    Size = int(input("Enter number of strings : "))
    Data = []
    for i in range(Size):
        Value1 = input("Enter string : ")
        Data.append(Value1)
        
    print("Input Data : ", Data)

    FData = list(filter(CheckLength, Data))
    print("Data after filter : ", FData)

if __name__ == "__main__":
    main()