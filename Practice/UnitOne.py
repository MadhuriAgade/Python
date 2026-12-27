# a = int(input("Enter first number:"))
# b = int(input("Enter second number:"))

# print("Addition =",a+b)
# print("Subtraction =",a-b)
# print("Multiplication =",a*b)
# print("Division =",a/b)
# print("Modulus =",a%b)
# print("Floor Division =",a//b)
# print("Power=",a**b)

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
c = int(input("Enter Third number:"))
if a>=b and a>=c:
    print("Largest",a)
elif b>=a and b>=c:
    print("Largest",b)
else:
    print("Largest",c)    
