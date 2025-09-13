"""
Workflow of Project:
1. Input from user(Rock ->R, Paper ->P, Scissor ->S)
2. Computer choice (Computer will choose Randomly not conditionaly)
3. Result print

Cases:
A- Rock
Rock - Rock = tie
Paper - Paper = tie
Scissor - Scissor = tie
Rock - Paper = Paper win
Rock - Scissor = Rock win
Paper - Scissor =Scissor win

"""

import random

item_list =["R","P","S"]

while True:
    user_choice = input("Enter your move ( Rock->R, Paper->P, Scissor->S,Quit ->Q ) = ").strip().upper()
    
    if user_choice == "Q":
        print("Thanks for playing! 👍")
        break
    
    if user_choice not in item_list:
        print("Invaild choice! Please enter R , P or S.")
        continue
    
    computer_choice = random.choice(item_list)
    print(f"User choice = {user_choice}, Computer Choice = {computer_choice}")
    
    if user_choice==computer_choice:
        print("Tie, Both choice are same.")
    elif user_choice == "R":
        if computer_choice == "P":
            print("Computer are Win! (Paper covers Rock)")
        else:
            print("User are Win! (Rock smashes Scissor)")

    elif user_choice == "P":
        if computer_choice == "R":
            print("User are Win! (Paper covers Rock)")
        else:
            print("Computer are Win!  (Scissor cuts Paper)")
            
    elif user_choice == "S":
        if computer_choice == "R":
            print("Computer are Win! (Rock smashes Scissor)")
        else:
            print("User are Win! (Scissor cuts Paper)")
    