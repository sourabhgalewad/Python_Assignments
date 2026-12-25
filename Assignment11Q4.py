def ReverseNumber(No):
    Rev = 0
    while (No != 0):
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10
        
    return Rev

def main():
    Value1 = int(input("Enter the number : "))
    Ans = ReverseNumber(Value1)
    print(Ans)

if __name__ == "__main__":
    main()