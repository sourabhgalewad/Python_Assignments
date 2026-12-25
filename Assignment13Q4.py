def DisplayBinary(No):
    if (No == 0):
        print(0)
        return
    Binary = ""
    while (No > 0):
        Rem = No % 2
        Binary = str(Rem) + Binary
        No = No // 2
    print(Binary)

def main():
    Value1 = int(input("Enter the number : "))
    DisplayBinary(Value1)

if __name__ == "__main__":
    main()