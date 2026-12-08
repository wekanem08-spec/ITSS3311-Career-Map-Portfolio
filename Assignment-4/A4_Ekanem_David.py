import random
beats = {"rock": "scissors",
         "paper": "rock", 
         "scissors": "paper"}

wins = 0
losses = 0
ties = 0
playing = True
while playing:
    player_choice=input("Choose rock, paper, or scissors:")
    computer_choice=random.choice(["rockm","paper","scissors"])
    if player_choice==computer_choice:
        print ("It was a tie!")
        ties += 1 
    elif beats[player_choice]== computer_choice:
        print("You win!")
        wins +=1
    else:
        print("Computer wins!")
        losses +=1

    again = input("Play again? (Y/N):").upper()
    if again != "Y":
        playing = False
Final_score=(f)