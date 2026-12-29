from functools import reduce

Minimum = lambda A, B : A if (A < B) else B

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value1 = int(input("Enter element : "))
        Data.append(Value1)
        
    print("Input Data : ", Data)

    RData = reduce(Minimum, Data)
    print("Data after reduce : ", RData)

if __name__ == "__main__":
    main()