x = [' '] * 9

def tamplate():
    u = 0
    for i in range(9):
        u+=1
        print ( i+1 ,end=" " )
        if u % 3 == 0 :
            print("")
    print("\n\n")


def show_game():
    for i in range(9):
        if (i + 1) % 3 == 0:
            print(x[i], end="\n")
            if i != 8:
                print("--+---+--")
        else:
            print(x[i], end=" | ")

# def print_board():
#     u = 0
#     for i in x :
#         u +=1
#         print(i.join(["|"]* 2) , end=""  )
#         if u % 3 == 0 :
#             print("")


def LOGIC():
    j = 0
    while ' ' in x :
        j += 1
        if j % 2 == 0 :
            print("You are a player O: ")
            value = int(input("Enter the value: "))
            if value in range(1,10):
                if x[value -1] == " ":
                    x[value  -1] = "O"
                else:
                    print("it already chosen before, choose another place")
                    j -= 1
            else:
                print("Invalid input. Try again.")
        else:
            print("You are a player X: ")
            value = int(input("Enter the value: "))
            if value in range(1,10):
                if x[value -1] == " ":
                    x[value  -1] = "X"
                else:
                    print("it already chosen before, choose another place")
                    j -= 1
            else:
                print("Invalid input. Try again.")
        show_game()



tamplate()
show_game()
# print_board()
LOGIC()




# x=0
# for row in baha:
#     x+=1
#     if x%3 == 0:
#         print(f" | ".join(row), end="\n")
#     else:
#         print(f" | ".join(row) , end="\n")
#         print(f"--+---+--")



