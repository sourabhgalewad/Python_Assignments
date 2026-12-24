def DisplayEven(No):
    for i in range(1, No + 1):
        if i % 2 == 0:
            print(i)

def main():
    Value1 = int(input("Enter the number : "))
    DisplayEven(Value1)

if __name__ == "__main__":
    main()