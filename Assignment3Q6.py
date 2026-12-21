import sys

No = input("Enter data : ")

print("Data type :", type(No))
print("Memory address :", id(No))
print("Size in bytes :", sys.getsizeof(No))