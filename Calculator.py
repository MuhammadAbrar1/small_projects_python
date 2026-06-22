while True:

    first_number=float(input("number 1: "))
    operation=input("operation: ")
    second_number=float(input("number 2: "))

    if operation=="+":
        print(first_number+second_number)
    elif operation=="*":
        print(first_number*second_number)
    elif operation=="-":
        print(first_number-second_number)

    elif operation=="/":
        if second_number!=0:
            print(first_number/second_number)
        else:
            print("not divisible by zero")
    elif operation=="**":
        print(first_number**second_number)
    
    else:
        print("typing error")