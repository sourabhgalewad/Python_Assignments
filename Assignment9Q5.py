def CheckDivisible(No):
    if (No % 3 == 0 and No % 5 == 0):
        print("This number is divisible by 3 and 5")
    else:
        print("This number is not divisible by 3 and 5")

def main():
    Value1 = int(input("Enter the number : "))
    CheckDivisible(Value1)

if __name__ == "__main__":
    main()