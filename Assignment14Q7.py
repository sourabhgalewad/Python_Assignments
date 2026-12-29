Divisible = lambda No : (No % 5 == 0)

def main():
    Value1 = int(input("Enter the number : "))
    
    Ans = Divisible(Value1)
    
    if (Ans == True):
        print("number is divisible by 5")
    else:
        print("number is not divisible by 5")

if __name__ == "__main__":
    main()