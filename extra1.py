a = int(input("Enter a number:"))
b = int(input("Enter a number:"))
c = int(input("Enter a number:"))

largest = 0

if a > b and a > c:
    largest = a
elif b > a and b > c:
    largest = b
else:
    largest = c

print(largest)