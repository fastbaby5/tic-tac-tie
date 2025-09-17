# from colorama import init, Fore, Style
# init(autoreset=True) 
jo = (f" Tamplate to know \n each number place:\n\n        1|2|3\n        4|5|6\n        7|8|9\n\n")
print(jo)
# print ("\n1|2|3\n4|5|6\n7|8|9")


# for i in range(10):
#     print(i)
baha = [[" "," "," "],
        [" "," "," "],
        [" "," "," "]]



def show_game(baha):
    x=0
    for row in baha:
        x+=1
        if x == 3:
            print(f" | ".join(row))
        else:
            print(f" | ".join(row))
            print(f"--+---+--")

def start_game():
    x=0
    while True:
        if (
    # Rows
    (baha[0][0] == "X" and baha[0][1] == "X" and baha[0][2] == "X") or
    (baha[1][0] == "X" and baha[1][1] == "X" and baha[1][2] == "X") or
    (baha[2][0] == "X" and baha[2][1] == "X" and baha[2][2] == "X") or
    # Columns
    (baha[0][0] == "X" and baha[1][0] == "X" and baha[2][0] == "X") or
    (baha[0][1] == "X" and baha[1][1] == "X" and baha[2][1] == "X") or
    (baha[0][2] == "X" and baha[1][2] == "X" and baha[2][2] == "X") or
    # Diagonals
    (baha[0][0] == "X" and baha[1][1] == "X" and baha[2][2] == "X") or
    (baha[0][2] == "X" and baha[1][1] == "X" and baha[2][0] == "X")):
            print("Player X wins!")
            return False
        elif (
    # Rows
    (baha[0][0] == "O" and baha[0][1] == "O" and baha[0][2] == "O") or
    (baha[1][0] == "O" and baha[1][1] == "O" and baha[1][2] == "O") or
    (baha[2][0] == "O" and baha[2][1] == "O" and baha[2][2] == "O") or
    # Columns
    (baha[0][0] == "O" and baha[1][0] == "O" and baha[2][0] == "O") or
    (baha[0][1] == "O" and baha[1][1] == "O" and baha[2][1] == "O") or
    (baha[0][2] == "O" and baha[1][2] == "O" and baha[2][2] == "O") or
    # Diagonals
    (baha[0][0] == "O" and baha[1][1] == "O" and baha[2][2] == "O") or
    (baha[0][2] == "O" and baha[1][1] == "O" and baha[2][0] == "O")):
            print("Player O wins!")
            return False
        else:
                if (baha[0][0] == " " or baha[0][1] == " " or baha[0][2] == " " or baha[1][0] == " " or baha[1][1] == " " or baha[1][2] == " " or baha[2][0] == " " or baha[2][1] == " " or baha[2][2] == " "):
                        x+=1
                        if x % 2 == 0 :
                            place = input("\nyou are a player O: \nchose a place: ")
                            print(jo)
                            match place:
                                case "1" :
                                    if baha [0][0] == " " :
                                        baha [0][0] = "O"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "2" :
                                    if baha [0][1] == " " :
                                        baha [0][1] = "O"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "3" :
                                    if baha [0][2] == " " :
                                        baha [0][2] = "O"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "4" :
                                    if baha [1][0] == " " :
                                        baha [1][0] = "O"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "5" :
                                    if baha [1][1] == " " :
                                        baha [1][1] = "O"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "6" :
                                    if baha [1][2] == " " :
                                        baha [1][2] = "O"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "7" :
                                    if baha [2][0] == " " :
                                        baha [2][0] = "O"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "8" :
                                    if baha [2][1] == " " :
                                        baha [2][1] = "O"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "9" :
                                    if baha [2][2] == " " :
                                        baha [2][2] = "O"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case _:
                                    print("Invalid input. Try again.")
                                    x-=1
                            show_game(baha)
                        else:
                            place = input("\nyou are a player X: \nchose a place: ")
                            print(jo)
                            match place:
                                case "1" :
                                    if baha [0][0] == " " :
                                        baha [0][0] = "X"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "2" :
                                    if baha [0][1] == " " :
                                        baha [0][1] = "X"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "3" :
                                    if baha [0][2] == " " :
                                        baha [0][2] = "X"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "4" :
                                    if baha [1][0] == " " :
                                        baha [1][0] = "X"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "5" :
                                    if baha [1][1] == " " :
                                        baha [1][1] = "X"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "6" :
                                    if baha [1][2] == " " :
                                        baha [1][2] = "X"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "7" :
                                    if baha [2][0] == " " :
                                        baha [2][0] = "X"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "8" :
                                    if baha [2][1] == " " :
                                        baha [2][1] = "X"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case "9" :
                                    if baha [2][2] == " " :
                                        baha [2][2] = "X"
                                    else:
                                        print ("it already chosen before, choose another place")
                                        x-=1
                                case _:
                                    print("Invalid input. Try again.")
                                    x-=1
                            show_game(baha)
                else:
                    print("all the places are full")
                    return False

show_game(baha)
start_game()








# print (baha)
# x=True

# while x == True:
#     for u in len(10):
#         if u%2 == 1:
#             print("Player 1 time")
#             chose =int(input("choose a place to put ur 'O' by entering the number of the place:  "))


