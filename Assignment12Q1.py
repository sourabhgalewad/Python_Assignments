def CheckVowel(Ch):
    if (Ch in ('a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U')):
        return True
    else:
        return False

def main():
    Value1 = input("Enter the character : ")
    Ans = CheckVowel(Value1)
    if (Ans):
        print("is Vowel")
    else:
        print("is Consonant")

if __name__ == "__main__":
    main()