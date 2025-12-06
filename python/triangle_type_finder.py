a = float(input("Side A: "))
b = float(input("Side B: "))
c = float(input("Side C: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Invalid")
elif a + b <= c or a + c <= b or b + c <= a:
    print("Invalid")
elif a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")