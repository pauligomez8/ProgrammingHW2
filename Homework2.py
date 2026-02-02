try:
    gross = float(input("Enter gross salary:"))
    children = int(input("Enter number of children:"))

    if gross < 1000:
        tax = 0.10
    elif gross < 2000:
        tax = 0.12
    elif gross < 4000:
        tax = 0.14
    else:
        tax = 0.18
    if gross < 2000:
        tax = tax - children * 0.01
    else:
        tax = tax - children * 0.005

    net = gross - (gross * tax)

    print("Net:", net)

except:
    print("Error")