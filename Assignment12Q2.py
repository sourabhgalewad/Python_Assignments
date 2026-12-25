def DisplayFactors(No):
    for i in range(1, No + 1):
        if (No % i == 0):
            print(i)

def main():
    Value1 = int(input("Enter the number : "))
    DisplayFactors(Value1)

if __name__ == "__main__":
    main()