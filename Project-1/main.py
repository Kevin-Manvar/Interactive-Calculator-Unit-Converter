def Arithmatic():
    print("\n ___Arithmatic Calculator___")
    print("1\.Addition")
    print("2\.Subtraction")
    print("3\.Multiplicatin")
    print("4\.Division")

    choice = input("Enter you choice (1-4):")
    a = float(input("Enter First Number :"))
    b = float(input("Enter second Number :"))   
    
    if choice == "1":
        print("result :", a + b)
    elif choice == "2":
                print("result :", a - b)
    elif choice == "3":
                print("result :", a * b)
    elif choice == "4":
                if b != 0:
                    print("ÿou cannot divide by zero")
                else:
                         print("result :", a / b)

def Currency_Converter():
    print("\n ___currency converter___")
    print("1.INR to USD")
    print("2.USD to INR")

    choice = input("Choose Converter")
    amount = float(input("Enter the amount:"))

    usd_rate=92

    if choice == "1":
        print("INR :", amount*usd_rate) 
    elif choice == "2":
        print("USD :", amount/usd_rate)
    else:
        print("invalid choice !")


def Unit_Conveter():
    print("\n __Unit Converter__")
    print("1. KM To MILES")
    print("2. MILES To KM")
    print("3. KG To GRAMS")
    print("4. GRAMS To KG")
    print("5. CELSIUS To FAHRENHEIT")
    print("6. FAHRENHEIT To CELSIUS")

    choice = input("Choose COnversion :")
    value = float(input("Enter value :"))

    if choice == "1":
        print("MILES :",value*0.621371)
    elif choice == "2":
        print("KM :",value/0.621371)
    elif choice == "3":
        print("GRAMS :",value*1000)
    elif choice == "4":
        print("KG :",value/1000)
    elif choice == "5":
        print("FAHRENHEIT :",(value*9/5)*32)
    elif choice == "6":
        print("CELSIUS :",(value-32)*5/9 )  
    else:
        print("Invalid choice!")

while True:
    print("\n")
    print("___CLI UTILITY APP___")
    print("1\.Arithmatic Calculator") 
    print("2\.Currency_Converter") 
    print("3\.Unit_Conveter")

    choice = input("\nenter the operation :")

    if choice == "1":
        Arithmatic()
    elif choice == "2":
        Currency_Converter()
    elif choice == "3":
        Unit_Conveter()
    elif choice == "4":
        print("Thank you for using CLI UTILITY APP")
        break
    else:
        print("Invalid choice! Try again...")



        



