time = int(input("Introduce a time to verify if you have to eat "))

match time:
    case 7:
        print("Breakfast time")
    case 13:
        print("Lunch time")
    case 21:
        print("Dinner time")
    case _:
        print("It isn't time to eat, go to the gym!")
        
month = input("Enter a month ")
month = month.lower()

match month:
    case "september"|"august":
        print("Start of the university")
    case "june"|"may":
        print("End of the university")
    case _:
        print("You must be resting or studing")