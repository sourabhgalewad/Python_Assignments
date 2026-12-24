def Cube(No):
    return No * No * No

def main():
    Value1 = int(input("Enter the number : "))
    Ans = Cube(Value1)
    print(Ans)

if __name__ == "__main__":
    main()