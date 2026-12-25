def DisplayGrade(Marks):
    if (Marks >= 75):
        print("Distinction")
    elif (Marks >= 60):
        print("First Class")
    elif (Marks >= 50):
        print("Second Class")
    else:
        print("Fail")

def main():
    Value1 = float(input("Enter the marks : "))
    DisplayGrade(Value1)

if __name__ == "__main__":
    main()