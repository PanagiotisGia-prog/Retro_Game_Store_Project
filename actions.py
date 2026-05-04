import consoles
import games
from games import games_packed

basket = []

def browse(user):
    global consoles
    print("What would you like to browse?\n-> Nintendo\n-> Sony\n-> Microsoft\n-> Sega")
    choice = input("\n-> ").title()
    
    match choice:
        case "Nintendo":
            choose_shelve = input("You want to browse on consoles or video games?\n-> Consoles\n-> Games\n\n->").lower()
            
            if choose_shelve == "consoles":
                print("")
                print("| NINTEDO HOME CONSOLES |")
                for console in consoles.home_consoles[0]:
                    print(f"-> {console.title()}")
                
                print("------------------------------")
                print("| NINTENDO HANDHELD CONSOLES |")
                for handheld in consoles.handheld_consoles[0]:
                    print(f"-> {handheld.title()}")    
            elif choose_shelve == "games":
                print("")
                print("| NES GAMES |")
                for nes in games_packed[0]:
                    print(f"-> {nes.title()}")
                
                print("---------------------")
                print("| SNES GAMES |")
                for snes in games_packed[1]:
                    print(f"-> {snes.title()}")

                print("------------------------------")
                print("| NINTEDO 64 GAMES |")
                for n64 in games_packed[2]:
                    print(f"-> {n64.title()}")

                print("------------------------------")
                print("| GAMECUBE GAMES |")
                for gamecube in games_packed[3]:
                    print(f"-> {gamecube.title()}")

                print("------------------------------")
                print("| WII GAMES |")
                for wii in games_packed[4]:
                    print(f"-> {wii.title()}")

                print("------------------------------")
                print("| WII U GAMES |")
                for wii_u in games_packed[5]:
                    print(f"-> {wii_u.title()}")

                print("------------------------------")
                print("| GAMEBOY GAMES |")
                for gameboy in games_packed[6]:
                    print(f"-> {gameboy.title()}")

                print("------------------------------")
                print("| GAMEBOY COLOR GAMES|")
                for gameboy_color in games_packed[7]:
                    print(f"-> {gameboy_color.title()}")

                print("------------------------------")
                print("| GAMEBOY ADVANCE/SP GAMES |")
                for gameboy_advance in games_packed[8]:
                    print(f"-> {gameboy_advance.title()}")

                print("------------------------------")
                print("| NINTENDO DS GAMES |")
                for nintendo_ds in games_packed[9]:
                    print(f"-> {nintendo_ds.title()}")
            else:
                print("Sorry I don't think we have that.")
        case "Sony":
            choose_shelve = input("You want to browse on consoles or video games?\n-> Consoles\n-> Games\n\n->").lower()
            
            if choose_shelve == "consoles":
                print("")
                print("| SONY HOME CONSOLES |")
                for consoles in consoles.home_consoles[1]:
                    print(consoles.title())

                print("------------------------------")
                print("| SONY HANDHELD CONSOLES |")
                for handheld in consoles.handheld_consoles[1]:
                    print(handheld.title())
            elif choose_shelve == "games":
                print("")
                print("| PLAYSTASION GAMES |")
                for ps1 in games_packed[10]:
                    print(f"-> {ps1.title()}")
                
                print("------------------------------")
                print("| PLAYSTATION 2 GAMES |")
                for ps2 in games_packed[11]:
                    print(f"-> {ps2.title()}")

                print("------------------------------")
                print("| PLAYSTATION 3 GAMES |")
                for ps3 in games_packed[12]:
                    print(f"-> {ps3.title()}")

                print("------------------------------")
                print(" PLAYSTATION PORTABLE GAMES")
                for psp in games_packed[13]:
                    print(f"-> {psp.title()}")

                print("------------------------------")
                print("| PLAYSTATION PORTABLE VITA GAMES |")
                for psp_vita in games_packed[14]:
                    print(f"-> {psp_vita.title()}")
            else:
                print("Sorry I don't think we have that.")
        case "Microsoft":
            choose_shelve = input("You want to browse on consoles or video games?\n-> Consoles\n-> Games\n\n->").lower()
            
            if choose_shelve == "consoles":
                print("")
                print("| MICROSOFT HOME CONSOLES |")
                for consoles in consoles.home_consoles[2]:
                    print(f"-> {consoles.title()}")
            elif choose_shelve == "games":
                print("")
                print("| XBOX GAMES |")
                for xbox in games_packed[15]:
                    print(f"-> {xbox.title()}")
                
                print("------------------------------")
                print("| XBOX 360 GAMES |")
                for xbox_360 in games_packed[16]:
                    print(f"-> {xbox_360.title()}")
            else:
                print("Sorry I don't think we have that.")
        case "Sega":
            choose_shelve = input("You want to browse on consoles or video games?\n-> Consoles\n-> Games\n\n->").lower()
            
            if choose_shelve == "consoles":
                print("")
                print("| SEGA HOME CONSOLES |")
                for consoles in consoles.home_consoles[3]:
                    print(f"-> {consoles.title()}")
                
                print("------------------------------")
                print("| SEGA HANDHELD CONSOLES |")
                for handheld in consoles.handheld_consoles[2]:
                    print(f"-> {handheld.title()}")
            elif choose_shelve == "games":
                print("")
                print("| SEGA SATURN GAMES |")
                for saturn in games_packed[17]:
                    print(f"-> {saturn.title()}")

                print("------------------------------")
                print("| DREAMCAST GAMES |")
                for dreamcast in games_packed[18]:
                    print(f"-> {dreamcast.title()}")

                print("------------------------------")
                print("| SEGA GENESIS/NOMAD GAMES |")
                for genesis in games_packed[19]:
                    print(f"-> {genesis.title()}")

                print("------------------------------")
                print("| NEO GEO GAMES |")
                for neo_geo in games_packed[20]:
                    print(f"-> {neo_geo.title()}")
            else:
                print("Sorry I don't think we have that.")
        case _:
            print("Sorry we only have the following consoles and games!")

def buy(user):
    global consoles, games, basket
    choice = input("\nYou want to buy a console or a video game? Enter \"Console\" or \"Games\": ").title()

    if choice == "Console" or choice == "Consoles":
        product = input("What would you like to buy: ").lower()
        
        if product in basket:
            print("You've already bought this item.\n")
            return

        for i in range(0, len(consoles.handheld_consoles)):
            if product in consoles.handheld_consoles[i]:
                print(f"{product.title()} is available let me put that in your basket.")
                consoles.handheld_consoles[i].remove(product)
                basket.append(product)
                return
        for i in range(0, len(consoles.home_consoles)):            
            if product in consoles.home_consoles[i]:
                print(f"{product.title()} is available let me put that in your basket.")
                consoles.home_consoles[i].remove(product)
                basket.append(product)
                return
        print(f"Sorry but {product.title()} is not available.")
    elif choice == "Games" or choice == "Game":
        product = input("\nWhat would you like to buy: ").lower()

        if product in basket:
            print("You've already bought this item.\n")
            return

        if product in games.nes_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.nes_games.remove(product)
            basket.append(product)
        elif product in games.snes_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.snes_games.remove(product)
            basket.append(product)
        elif product in games.n64_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.n64_games.remove(product)
            basket.append(product)
        elif product in games.gamecube_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.gamecube_games.remove(product)
            basket.append(product)
        elif product in games.wii_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.wii_games.remove(product)
            basket.append(product)
        elif product in games.wii_u_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.wii_u_games.remove(product)
            basket.append(product)
        elif product in games.gameboy_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.gameboy_games.remove(product)
            basket.append(product)
        elif product in games.gameboy_color_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.gameboy_color_games.remove(product)
            basket.append(product)
        elif product in games.gameboy_advance_sp_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.gameboy_advance_sp_games.remove(product)
            basket.append(product)
        elif product in games.nintendo_ds_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.nintendo_ds_games.remove(product)
            basket.append(product)
        elif product in games.playstation_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.playstation_games.remove(product)
            basket.append(product)
        elif product in games.playstation_2_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.playstation_2_games.remove(product)
            basket.append(product)
        elif product in games.playstation_3_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.playstation_3_games.remove(product)
            basket.append(product)
        elif product in games.psp_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.psp_games.remove(product)
            basket.append(product)
        elif product in games.psp_vita_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.psp_vita_games.remove(product)
            basket.append(product)
        elif product in games.xbox_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.xbox_games.remove(product)
            basket.append(product)
        elif product in games.xbox_360_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.xbox_360_games.remove(product)
            basket.append(product)
        elif product in games.sega_saturn_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.sega_saturn_games.remove(product)
            basket.append(product)
        elif product in games.dreamcast_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.dreamcast_games.remove(product)
            basket.append(product)
        elif product in games.sega_genesis_nomad_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.sega_genesis_nomad_games.remove(product)
            basket.append(product)
        elif product in games.game_gear_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.game_gear_games.remove(product)
            basket.append(product)
        elif product in games.neo_geo_games:
            print(f"{product.title()} is available let me put that in your basket.")
            games.neo_geo_games.remove(product)
            basket.append(product)
        else:
            print(f"Sorry but {product.title()} is not available.")
    else:
        print("Please only enter \"Consoles\" or \"Games\".\n")
