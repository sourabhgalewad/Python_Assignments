def SumDigits(No):
    Sum = 0
    while (No != 0):
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10
        
    return Sum

def main():
    Value1 = int(input("Enter the number : "))
    Ans = SumDigits(Value1)
    print(Ans)

if __name__ == "__main__":
    main()