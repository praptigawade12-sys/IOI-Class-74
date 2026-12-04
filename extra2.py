n = int(input("Enter a number:"))
r = n
s = 0
while r > 0:
    d = r%10
    s += d**3
    r = r//10

if s == n:
    print("It is an Armstrong number")
else:
    print("It is not an Armstrong number")