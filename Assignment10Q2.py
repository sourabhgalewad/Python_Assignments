def CountDigit(No):
    Count = 0
    while (No != 0):
        Count = Count + 1
        No = No // 10
        
    return Count

def main():
    Value1 = int(input("Enter the number : "))
    Ans = CountDigit(Value1)
    print(Ans)

if __name__ == "__main__":
    main()