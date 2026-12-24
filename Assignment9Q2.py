
def CheckGreater(No1, No2):
    if (No1 > No2):
        print(No1, "is the greater")
    else:
        print(No2, "is the greater")

def main():
    Value1 = int(input("Enter the first no : "))
    Value2 = int(input("Enter the second no : "))
    CheckGreater(Value1, Value2)

if __name__ == "__main__":
    main()