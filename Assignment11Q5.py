def CheckPalindrome(No):
    Temp = No
    Rev = 0
    while (No != 0):
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10
        
    return (Temp == Rev)

def main():
    Value1 = int(input("Enter the number : "))
    Ans = CheckPalindrome(Value1)
    if (Ans):
        print("Number is palindrome")
    else:
        print("Number is not palindrome")

if __name__ == "__main__":
    main()