import random

def demanarJugadors():
    """
    asks the user the number of players, uses recursion to simulate a loop
    :return: the number of players
    """
    try: p=int(input("Introdueix el numero de jugadors: "))
    except ValueError:
        print("Introdueix un numero")
        return demanarJugadors()
    if p not in range(2,5):
        print("Introdueix un numero entre 2 y 4")
        return demanarJugadors()
    else: return p

def ask_names(num_players):
    """
    asks for the names of the players
    :param num_players: it is the number of players in the match
    :return: an array containing the names of each player
    """
    names=[]
    for n in range(num_players):
        name=input(f"Jugador {n+1}, introueix el teu nom: ")
        names.append(name)
    return names

def crearJugadors(player_num:int):
    """
    creates the scoreboards of the players, also calls the function ask_names and adds the names to the scoreboard
    :param player_num: it's the number of players in the match
    :return: an array containing a scoreboard of each player and the names of the players
    """
    jugadors=[]
    for i in range(player_num):
        jugadors.append([])
        for j in range(6):
            jugadors[i].append(0)
    names = ask_names(player_num)
    jugadors.append(names)
    return jugadors

def inicialitzarPartida():
    """
    groups functions used to inicialise the game
    :return: the array that crearJugadors() creates
    """
    num = demanarJugadors()
    return crearJugadors(num)

def tirarDaus(die_throws:int):
    """
    logic of throwing dice, makes an internal array to save the times a face shows up
    :param die_throws: the times it has to throw the die
    :return: returns the internal array
    """
    face = [0,0,0,0,0,0]
    for i in range(die_throws):
        dice_result = random.randint(1, 6)
        face[dice_result-1] += 1
    return face

def jugarPartida(players):
    """
    asks of the player how many times they want to throw the dice, after asking calls tirarDaus and saves the internal
    array to the player scoreboard
    :param players: the array containing the players, needs -1 because the last position are the names
    :return: returns the modified player array
    """
    for i in range(len(players)-1):
        how_many=0
        error = True
        while error:
            try :  how_many = int(input(f"jugador {i+1}, Introdueix de 1 a 18 el numero de daus que vulguis llençar: "))
            except ValueError:
                print("Introdueix un numero")
            else:
                if how_many in range(1,19):
                    error = False
                else:
                    print("Introdueix un numero entre 1 y 18")
        players[i] = tirarDaus(how_many)
    return players

def formatejaResultats(player):
    """
    reads the player array and calculates the resulting points and saves them into an internal array
    :param player: the player array after the dies have been thrown, needs -1 because the last position are the names
    :return: returns the internal point array
    """
    points=[]
    for i in range(len(player)-1):
        side = 0
        points.append(0)
        result = 0
        print(f"\nEls resultats de les tirades del jugador {i+1} son les seguents:")
        while side <= 6:
            if side == 6:
                points[i] += result
                print(f"el jugador {i + 1} te {result} punts")
                side+=1
            elif player[i][side] in range(1,4):
                print(f"la tirada de dau {side+1} ha sortit {player[i][side]} vegades")
                result+=side+1
                side += 1
            elif player[i][side]>3:
                print(f"la tirada de dau {side+1} ha superat el llindar i el jugador {i+1} ha perdut automaticament")
                points[i] = -1
                side=7
            else: side+=1
    return points

def avaluarGuanyador(points_array):
    """
    uses the points array created by formatejaResultats to get the highest score, then saves the position of that score
    :param points_array: the points array created by formatejaResultats
    :return: returns the position of the highest score, that would be equal to the player
    """
    highest_score=0
    guanyador = None
    for i in range(len(points_array)):
        if points_array[i]>highest_score:
            highest_score=points_array[i]
            guanyador=i
    return guanyador

def avaluarPartida(list_of_dice):
    """
    groups the functions which use is evaluating the match and calls them
    also prints which player won, their name and points
    :param list_of_dice: the points array created by formatejaResultats
    :return: nothing
    """
    point = formatejaResultats(list_of_dice)
    winner = avaluarGuanyador(point)
    l = len(list_of_dice)
    if winner is not None:
        print(f"\nel jugador {winner+1} de nom {list_of_dice[l-1][winner]} ha guanyat amb {point[winner]} punts")
    else: print("cap jugador ha guanyat")


def main():
    """
    the main function
    groups the functions grouping the others and calls them all
    :return:
    """
    player_arr = inicialitzarPartida()
    player_arr_modified = jugarPartida(player_arr)
    avaluarPartida(player_arr_modified)

if __name__ == "__main__":
    main()