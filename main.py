import actions

print("------------------------------------------")
print("| 🕹️  WELCOME TO THE RETRO GAMES STORE 🎮 |")
print("------------------------------------------")

user_just_entered = True

user = input("How can I help you\n-> Browsing\n-> Buy\n-> Check your basket\n-> Leave\n\n-> ").lower()
print("----------------------")

while True:
    if user_just_entered == False:
        user = input("Anything else?\n-> Browsing\n-> Buy\n-> Check your basket\n-> Leave\n\n-> ").lower()

    if user == "browsing" or user == "browse":
        actions.browse(user)
        print("")
        user_just_entered = False
        continue
    elif user == "buy":
        actions.buy(user)
        print("")
        user_just_entered = False
        continue
    elif user == "check your basket" or user == "basket" or user == "check":
        print("Your basket:\n")
        for items in actions.basket:
            print(f"-> {items}")
        print("")
        user_just_entered = False
        continue
    elif user == "leave":
        print("Please come again!")
        break
    else:
        print("Sorry I can't help you with that.")
        user_just_entered = False
        continue;
