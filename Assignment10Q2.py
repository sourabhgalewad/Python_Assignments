def Summation(No):
    Sum = 0
    for i in range(1, No + 1):
        Sum = Sum + i
    return Sum

def main():
    Value1 = int(input("Enter the number : "))
    Ans = Summation(Value1)
    print(Ans)

if __name__ == "__main__":
    main()