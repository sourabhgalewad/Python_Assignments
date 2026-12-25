def DisplayReverse(No):
    for i in range(No, 0, -1):
        print(i)

def main():
    Value1 = int(input("Enter the number : "))
    DisplayReverse(Value1)

if __name__ == "__main__":
    main()