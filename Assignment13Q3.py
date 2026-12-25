def CheckPerfect(No):
    if (No <= 0):
        return False
    Sum = 0
    for i in range(1, No):
        if (No % i == 0):
            Sum = Sum + i
            
    return (Sum == No)

def main():
    Value1 = int(input("Enter the number : "))
    Ans = CheckPerfect(Value1)
    if (Ans):
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()