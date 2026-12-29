CheckOdd = lambda No : (No % 2 != 0)

def main():
    Value1 = int(input("Enter the number : "))
    
    Ans = CheckOdd(Value1)
    
    print(Ans)

if __name__ == "__main__":
    main()