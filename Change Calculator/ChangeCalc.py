money = float(input("Please enter an amount in dollars and cents: ")) * 100

quarters = int(money/25)
money -= quarters * 25 #could also be money %= 25

dimes = int(money/10)
money -= dimes * 10 #could also be money %= 10

nickels = int(money/5)
money -= nickels * 5 #could also be money %= 5

pennies = int(money)

print("The minimum amount of coins needed is " + str(quarters + dimes + nickels + pennies) + ":")
print(str(quarters) + " Quarters")
print(str(dimes) + " Dimes")
print(str(nickels) + " Nickels")
print(str(pennies) + " Pennies")