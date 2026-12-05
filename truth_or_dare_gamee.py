import random
truth=["do u have a girlfriend???❤️❤️🪄","what type of wife /husband qualities u want??❤️❤️","tell me ur most embarrassing moment or scene???!!😳","what is the secret talent u have??🤫","what is the biggest lie u tld to ur teacher??🙊","whats ur biggest fear,,.. where u have experianced badlyy??😭😟","tell me ur best day of ur life??☺️","whats ur worst day of ur life?? 😟","the most magical or imaginary thing 🪄or moment in your life","who was your fist crush? in which age? in which class? when??❤️","have u ever texted to wrong person and got embarressed or got a coincidence????😳","what is the silliest reason for u have cried??😭","what is the biggest waste of money u have ever bought??💸","have u evere pretended to be sick to skip plans??🤧","what is the wierdest food combination u like and enjoy??😋"]
dare=["go to bathroom and start singing loudly..🎤🎶","let everyone tickle you🤣","let someone among them put makeup on u💄","call someone elder and say' nothing bye'🤙📱","crack a joke🤣","laugh like a monster👽👺","have to do one task given by every one!!","lipink your other persons fav song and record a video📱🎤 ","speak in another language for next three rounds","do a mimic of everyone in the room","send a funny voice msg to your friend","do 10 pushups!!!"]

try:
    player_no=int(input("enter how many player are there in your gang ,whos gonna play: "))
except ValueError:
    print("enter valide number of players ")  

names=[]   #names of the players
for i in range(player_no):
    while True:
        name=input(f"enter the player {i+1}'s name:\n ").strip()    #players input
        if name:
            names.append(name)
            break
        else:
            print("enter valid name")

play_again="no"
next_round="yes"
while(play_again=="no"): 
    max_score={name:0 for name in names}      #new game           
    while(next_round=="yes"):         #round
        for i in range(player_no):
            print(f"=====================round {i+1}==================")
            random.shuffle(names)
            player=names[i]
            print(f"now player {player}'s turn") 

            while True:  
                t_d=input("choose truth or dare  !!!! \n if truth type 't' or if dare type 'd' \n").lower()#t
                if t_d not in ("t","d"):       #wrong input
                    print("invalid input broo put correct letter ...") 
                else:
                    break

            if t_d=="t":
                print("TRUTH:",random.choice(truth))        #truth...........
            elif t_d=="d":           #dare............
                print("DARE:",random.choice(dare))
            
            total_score=0
            high_score=0 
            for i in range(player_no-1):  #score calculation
                while True:
                    try:
                        sc=int(input("everyone score this person 0 to 5 score\n"))
                        if sc>=0 and sc<=5:
                            total_score+=sc  
                            break
                        else:
                            print("score must be 0 to 5")
                    except ValueError:
                        print("enter valid number")
            max_score[player]+=total_score
            if total_score>high_score:
                high_score=total_score

        next_round=input("want another round???\n yes or no\n")
    play_again=input("you want to stop???\n yes or no\n")

print("===========score board==============")
for player,score in max_score.items():
    print(f"final count ....\n player{i+1},{player}:{score} \n")
print(f"🥇🏆 the winner iss {max(max_score,key=max_score.get)} ")
print("thankyou for playing .... byeee")
