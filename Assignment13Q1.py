def AreaRectangle(Length, Width):
    Ans = Length * Width
    
    return Ans

def main():
    Value1 = float(input("Enter the length : "))
    Value2 = float(input("Enter the width : "))
    Ans = AreaRectangle(Value1, Value2)
    print(Ans)

if __name__ == "__main__":
    main()