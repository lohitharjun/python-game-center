import random
import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",password="PASSWORD",database="game_entry")
mycur=mycon.cursor()
query="create table if not exists gamescores(sno int auto_increment primary key,player_name varchar(50),game_type varchar(20),score int,winner varchar(15))"
mycur.execute(query)
def save_score(name,game,score,winner):
    mycur.execute("INSERT INTO gamescores (player_name, game_type, score,winner) VALUES (%s, %s, %s,%s)",(name,game,score,winner,))
    mycon.commit()
def rock_paper_scissor(name):
    print("\n\n   ***** rock paper scissor game *****   \n\n")
    player_points=0
    computer_points=0
    points = int(input("enter the victory point:"))
    while True:
        list=["rock","paper","scissor"]
        a=random.randint(0,2)
        computer_choice=list[a]
        player_choice=(input("enter your choice(rock,paper,scissor):")).lower()
        if computer_choice==player_choice:
            print("computer choice",computer_choice)
            print("match is draw")
            print("current score:","\n","your point:",player_points,"\n","computer point:",computer_points)
        elif player_choice == "scissor":
            print("computer choice",computer_choice)
            if computer_choice == "paper":
                print("you have won the round ")
                player_points=player_points+1
                print("current score:","\n","your point:",player_points,"\n","computer point:",computer_points)
            elif computer_choice == "rock":
                print("computer have won the round ")
                computer_points=computer_points+1
                print("current score:","\n","your point:",player_points,"\n","computer point:",computer_points)
        elif player_choice == "rock":
           print("computer choice",computer_choice)
           if computer_choice == "scissor":
                print("you have won the round")
                player_points=player_points+1
                print("current score:","\n","your point:",player_points,"\n","computer point:",computer_points)
           elif computer_choice == "paper":
               print("computer have won the round")
               computer_points=computer_points+1
               print("current score:","\n","your point:",player_points,"\n","computer point:",computer_points)
        elif player_choice == "paper":
            print("computer choice",computer_choice)
            if computer_choice == "rock":
                print("you have won the round")
                player_points=player_points+1
                print("current score:","\n","your point:",player_points,"\n","computer point:",computer_points)
            elif computer_choice == "scissor":
                print("computer won the round")
                computer_points=computer_points+1
                print("current score:","\n","your point:",player_points,"\n","computer point:",computer_points)
        else:
            print("invalid input")
        if player_points == points:
            break
        elif computer_points == points:
            break
        else:
            print()
    if player_points == points:
        print("congratulations you have won the match")
        winner="player"
    elif computer_points == points:
        print("computer has won the match better luck next time")
        winner="computer"
    else:
        print()
    save_score(name, "RPS", player_points,winner)
def circket(name):
    import random
    print("\n\n   ***** circket *****   \n\n")
    choice=""
    game=[1,2,3,4,5,6]
    a=random.randint(0,5)
    toss = input("enter your choice(odd/even):").lower()
    player_toss=int(input("enter the toss number:"))
    computer_toss=game[a]
    comp_choice=["bowling"]
    b=random.randint(0,1)
    player_score=0
    computer_score=0
    computer_choice=comp_choice[0]
    print("computer toss number",computer_toss)
    if (player_toss + computer_toss)%2==0:
        if toss=="even":
            print("you have won the toss")
            choice=input("enter your choice batting or bowling").lower()
        else:
            print("computer has won the toss")
            print("computer choose:",computer_choice)
    else:
        if toss=="odd":
            print("you have won the toss")
            choice=input("enter your choice batting or bowling").lower()
        else:
            print("computer has won the toss")
            print("computer choose:",computer_choice)
    #first innings
    while True:
        if computer_choice=="bowling" or choice=="batting":
            print("you are going to bat first!!")
            while True:
                #first innings
                player_game=int(input("enter your runs(1-6):"))
                computer_game=random.choice(game)
                print("computer's ball:",computer_game)
                if player_game == computer_game:
                    print("you have scored",player_score)
                    print("your wicket has gone")
                    print("chasing score",player_score+1)
                    break
                else:
                    player_score=player_score+player_game
            print()
            #second innings
            while True:
                computer_game=random.choice(game)
                player_game=int(input("enter your ball(1-6):"))
                print("computer runs",computer_game)
                if computer_game == player_game:
                    print("computer got out")
                    print("computer scored",computer_score)
                    if computer_score>player_score+1:
                        print("computer won the match")
                        winner="computer"
                        break
                    else:
                        print("you won the match")
                        winner="player"
                        break
                else:
                    computer_score=computer_score+computer_game
                    if computer_score>player_score+1:
                        print("computer won the match")
                        winner="computer"
                        break
        else:
            print("computer batting first!!")
            while True:
                #first innings
                player_game=int(input("enter your ball(1-6):"))
                computer_game=random.choice(game)
                print("computer's runs:",computer_game)
                if player_game == computer_game:
                    print("computer has scored",computer_score)
                    print("computer wicket wicket has gone")
                    print("chasing score",computer_score+1)
                    break
                else:
                    computer_score=computer_score+computer_game
            print()
            #second innings
            while True:
                computer_game=random.choice(game)
                player_game=int(input("enter your runs(1-6):"))
                print("computer ball",computer_game)
                if computer_game == player_game:
                    print("you got out")
                    print("you scored scored",player_score)
                    if player_score>computer_score+1:
                        print("you won the match")
                        winner="player"
                        break
                    else:
                        print("computer won the match")
                        winner="computer"
                        break
                else:
                    player_score=player_score+player_game
                    if player_score>computer_score+1:
                        print("you won the match")
                        winner="player"
                        break
        save_score(name, "CRICKET", player_score,winner)
        break

play="yes"
while play=="yes":
    print("1.rock paper scissor\n2.circket\n3.view the login")
    game=int(input("enter the game you are going to play:"))
    if game==1:
        name=input("enter your name:")
        print("you are going to play rock paper scissor")
        rock_paper_scissor(name)
    elif game==2:
        name=input("enter your name:")
        print("you are going to play circket")
        circket(name)
    elif game==3:
        try:
            mycur.execute("SELECT * FROM gamescores")
            rows = mycur.fetchall()
            print("\n----- GAME SCORE TABLE -----\n")
            for row in rows:
                print("ID:", row[0], "| Player:", row[1], "| Game:", row[2], "| Score:", row[3], "| winner:", row[4])
            mycon.close()
        except:
            print("no data to display")
    else:
        print("invalid choice!!")
    play=input("do you want to play again(yes/no)").lower()