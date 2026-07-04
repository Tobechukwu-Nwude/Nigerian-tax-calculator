#This is a Command Line Interface that is meant to be
# able to calculate the amount of tax that an individual
# would pay according to the Nigerian tax code system

#so how does this program work?
#it will first ask the individual, company or individual

def company():
    while True:
        try:
            taxable_income = float(input("Please input the gross profit made this year in your company: "))
            if taxable_income > 25000000.00:
                taxable_income *= 0.3
                print(f"You are paying {taxable_income:,.2f}")
                break
            else:
                print("you are a small boy")
                break
        except ValueError:
            print("Please enter a number.")

def individual():
    while True:
        try:
            taxable_income = float(input("Please input how much you earn in a year: "))
            if taxable_income > 800000:
                taxable_income -= 800000


                if taxable_income > 2200000:
                    tax1 = 2200000*0.15
                    taxable_income -= 2200000
                    if taxable_income >9000000:
                        tax2 = 9000000 * 0.18
                        taxable_income -= 9000000

                        if taxable_income > 13000000:
                            tax3 = 13000000 * 0.21
                            taxable_income -=13000000
                            if taxable_income > 25000000:
                                tax4 = 25000000 * 0.23
                                taxable_income -=25000000
                                tax5=taxable_income*0.25
                                tax = tax1+tax2+tax3+tax4+tax5

                                print(f"Your tax is {tax:,.2f} Naira only")
                            else:
                                tax = (taxable_income * 0.23) + tax1 + tax2 + tax3
                                print(f"Your tax is {tax:,.2f} Naira only")
                        else:
                            tax =(taxable_income*0.21)+ tax1 + tax2
                            print(f"Your tax is {tax:,.2f} Naira only")
                    else:
                        tax = (taxable_income * 0.18)+tax1
                        print(f"Your tax is {tax:,.2f} Naira only")
                else:
                    tax = taxable_income *0.15
                    print(f"Your tax is {tax:,.2f} Naira only")

            elif 1 <= taxable_income <= 800000:
                print(f"Your income of '{taxable_income:,.2f}' is too low to be taxed")
            else:
                print(f"your income of {taxable_income:,.2f} is not a reasonable amount")

        except ValueError:
            print("Please enter a number.")
while True:
    Response = input("Are you filing taxes for Yourself or for a business?(Myself/Business): ").capitalize()
    if Response == "Myself":
        individual()
        break
    elif Response == "Business":
        company()
        break
    else:
        print("You have entered and invalid input, please try again.")
