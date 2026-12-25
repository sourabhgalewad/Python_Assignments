def Addition(No1, No2):
    return No1 + No2

def Subtraction(No1, No2):
    return No1 - No2

def Multiplication(No1, No2):
    return No1 * No2

def Division(No1, No2):
    return No1 / No2

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Addition(Value1, Value2)
    print("Addition :", Ans)

    Ans = Subtraction(Value1, Value2)
    print("Subtraction :", Ans)

    Ans = Multiplication(Value1, Value2)
    print("Multiplication :", Ans)

    if (Value2 != 0):
        Ans = Division(Value1, Value2)
        print("Division :", Ans)
    else:
        print("Division : Cannot divide by zero")

if __name__ == "__main__":
    main()