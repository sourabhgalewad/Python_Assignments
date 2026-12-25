def DisplayForward(No):
    for i in range(1, No + 1):
        print(i)

def main():
    Value1 = int(input("Enter the number : "))
    DisplayForward(Value1)

if __name__ == "__main__":
    main()