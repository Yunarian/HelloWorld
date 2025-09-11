
choice = input("Fahrenheit to Celsius or Celsius to Fahrenheit? \n(1 for F to C; 2 for C to F)\n")
if int(choice) == 1:
    temperature = input("Enter degrees in Fahrenheit: \n")
    print(temperature, "degrees Fahrenheit is", round((int(temperature) - 32) * (5/9)), "degrees Celsius")

elif int(choice) == 2:
    temperature = input("Enter degrees in Celsius: \n")
    print(temperature, "degrees Celsius is", round(int(temperature) * (9/5) + 32), "degrees Fahrenheit")
