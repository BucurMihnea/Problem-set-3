x = int(input("Fraction: "))
y = int(input("/ "))

z = round(float(x / y), 2)

if z >= 0.99:
    print("F")
elif z <= 0.01:
    print("E")
else:
    print(int(z * 100))