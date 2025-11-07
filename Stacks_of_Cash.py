user = True

def dollar_rows():
    tempr = input("Please type the amount of rows you wish to print: ")
    money = "$"
    for i in range(int(tempr)):
        print(money)
        money = money + "$"


while user == True:
    response = input("Type an argument: ")
    if response.upper() == "ROWS":
        dollar_rows()
    else:
        print("That is not a valid argument. The only argument we support is rows. Please try again.")
