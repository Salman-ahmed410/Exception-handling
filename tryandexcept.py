try:
    input_value = int(input("enter a number: "))
    print("number is entered : ", input_value)
except ValueError as ex:
    print("wrong input type", ex)    