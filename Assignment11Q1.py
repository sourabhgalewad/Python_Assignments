def CheckPrime(No):
    if (No <= 1):
        return False
    for i in range(2, No):
        if (No % i == 0):
            return False
    return True

def main():
    Value1 = int(input("Enter the number : "))
    Ans = CheckPrime(Value1)
    
    if (Ans):
        print("Prime Number")
    else:
        print("Not Prime Number")

if __name__ == "__main__":
    main()