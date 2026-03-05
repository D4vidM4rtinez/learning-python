import random
def n_throw():
    throw:int = random.randint(0,2)
    if throw == 0:
        return 'z'
    elif throw == 1:
        return 'd'
    else:
        return 't'
    
def f_throw():
    throw:int = random.randint(0,1)
    if throw == 0:
        return 'z'
    else:
        return 'u'

def ask_players():
    try: return int(input("Introdueix cuantes persones jugaran: ")) 
    except ValueError: 
        print(f"Introdueix un numero")
        return ask_players()

def add_players(number:int):
    player:list = [[],[]] 
    for _ in range(number):
        player[0].append(0)
        player[1].append(21)

    return player

def eval_throws(throw:str, player:int):
    if throw == "d": return 2
    elif throw == "t": return 3
    elif throw == "u": return 1
    else: return 0
    
def show_throw(player:int, throw:str, value:int):
    print(f"la canasta del J{player + 1} es: {throw} que val {value} punts")

def eval_points(list:list, player:int, points:int):
    if list[0][player] == list[1][player]:
        return 'won'
    elif list[0][player] > list[1][player]:
        list[1][player] += 10
        return 'over'
    elif points == 0:
        return 'fail'

def show_results(player:int, list:list, show:str):
    if show == 'won':
        print(f"el J{player+1} ha guanyat amb {list[0][player]} points")
    elif show == 'over':
        print(f"El J{player+1} ha superat els seus punts objectiu, la seva nova puntuacio objectiu es: {list[1][player]}\n")
    elif show == 'fail':
        print(f"El J{player+1} ha fallat la seva tirada, els seus punts son: {list[0][player]}\n")
    # else:
    #     print(f"Els punts del J{player+1} son {list[0][player]}")

def calc_points(list:list, player:int, add_amount:int):
    list[0][player] += add_amount

def play_game(player_list:list):
    nThrow:bool = True
    player:int = 0
    winner_check:str = ''
    while winner_check != 'won':
        if player >= len(player_list[0]):
            player = 0

        if nThrow:
            throw = n_throw()
            points = eval_throws(throw, player)
            show_throw(player, throw, points)
            if points != 0:
                calc_points(player_list, player, points)
                nThrow = False
        else:
            throw = f_throw()
            points = eval_throws(throw, player)
            show_throw(player, throw, points)
            if points != 0: 
                calc_points(player_list, player, points)

        winner_check = eval_points(player_list, player, points)
        show_results(player, player_list, winner_check)

        if winner_check == 'fail':
            player+=1
            nThrow = True
            

if __name__=="__main__":
    players:list = add_players(ask_players())
    play_game(players)