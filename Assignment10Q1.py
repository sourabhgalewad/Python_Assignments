def DisplayTable(No):
    for i in range(1, 11):
        print(No * i)

def main():
    Value1 = int(input("Enter the number : "))
    DisplayTable(Value1)

if __name__ == "__main__":
    main()