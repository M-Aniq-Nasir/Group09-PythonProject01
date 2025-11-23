while True:
    try:
        x=float(input("Enter First Number: " ))
        y=float(input("Enter Second Number: " ))
        
        def calc(x,y):
            print("Addition: "+str(x+y))
            print("Subtraction: "+str(x-y))
            print("Multiplication: "+str(x*y))
            if y != 0:
                print("Division",str(x/y))
            else:
                print("Second number cannot be zero.")
        calc(x,y)
        break
    except:
        print("Please Enter numbers or operands correctly.")

