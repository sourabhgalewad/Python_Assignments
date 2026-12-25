def AreaCircle(Radius):
    Pi = 3.14
    Ans = Pi * Radius * Radius
    return Ans

def main():
    Value1 = float(input("Enter the radius : "))
    Ans = AreaCircle(Value1)
    print(Ans)

if __name__ == "__main__":
    main()