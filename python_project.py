import random
class InvalidMoveError(Exception):
    pass
score={'user':0,'com':0,'draw':0}
choice=['rock','paper','scissors']

def computerchoice():
    num=random.randint(0,2)
    return choice[num]

def userchoice():
    try:
        user=input('Enter your choice rock,paper,scissors:').lower()
        if user not in choice:
            raise InvalidMoveError(f"'{user}' is not a valid move.")
        return user
    except InvalidMoveError as e:
        print('Error:',e)
        return userchoice()
    
def updatescores(player):
    score[player]+=1


def winner(comchoice,userchoice):
    if ((userchoice=='paper' and comchoice=='rock') or (userchoice=='rock' and comchoice=='scissors') or (userchoice=='scissors' and comchoice=='paper')):
        return 'user'
    elif (userchoice==comchoice):
        return 'draw'
    else:
        return 'com'
    
def play():
    print("\nWelcome to Rock-Paper-Scissors!\n")    
    while True:
        user=userchoice()
        comchoice=computerchoice()
        print(f'\nuser choice:{user} \t computer choice:{comchoice}')
        player=winner(comchoice,user)
        updatescores(player)
        if(player=='com' or player=='user'):
            print(f'{player.upper()} HAS WON!!!')
        else:
            print('ITS A DRAW!!!')
        print(f"\nCurrent Scoreboard:\nUser: {score['user']} | Computer: {score['com']} | Draws: {score['draw']}\n")
        play_again=input('\nDo you wanna play again?(y-Yes/n-No):').lower()
        if(play_again!='y'):
            print(f"\nFinal Scoreboard:\nUser: {score['user']} | Computer: {score['com']} | Draws: {score['draw']}\n")
            print('\nThanks for playing!!!\n')
            break
play()
