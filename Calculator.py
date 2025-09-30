import math
def scientific_calculator():
    print("Scientific Calculator.")
    print("Available Operations.")
    print("1.Addition(+)")
    print("2.Subtraction(-)")
    print("3.Multiplication(+)")
    print("4.Division(/)")
    print("5.Square root()")
    print("6.Sine(sin)")
    print("7.Cosine(cos)")
    print("8.Tangent(tan)")
    print("9.Logarithm(log base 10)")
    print("10.Factorial(n!)")
    choice=input("Enter your choice:")
    if choice=='q':
        print("Exiting Calculator.")
        return
    elif choice in ["1","2","3","4"]:
        x=float(input("Enter 1st number:"))
        y=float(input("Enter 2nd number:"))
        if choice=='1':
            print("Addition",x+y)
        elif choice=='2':
            print("Subtraction",x-y)
        elif choice=='3':
            print("Multiplication",x*y)
        elif choice=='4':
            if y!=0:
                print("Division",x/y)
            else:
                print("Error: Division by zero")
    elif choice in ["5","6","7","8","9","10"]:
        x=float(input("Enter number:"))
        if choice=='5':
            print("Square root:",math.sqrt(x))
        elif choice=='6':
            print("Sine:",math.sin(x))
        elif choice=='7':
            print("Cosine",math.cos(x))
        elif choice=='8':
            print("Tangent",math.tan(x))
        elif choice=='9':
            print("Logarithm",math.log(x))
        elif choice=='10':
            print("Factorial",math.factorial(x))
scientific_calculator()