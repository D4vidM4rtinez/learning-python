import random

def demanarJugadors(): #asks user for how many players there will be only accepts between 2 and 4 players
    try: p=int(input("Introdueix el numero de jugadors: "))
    except ValueError:
        print("Introdueix un numero")
        return demanarJugadors()
    if p not in range(2,5):
        print("Introdueix un numero entre 2 y 4")
        return demanarJugadors()
    else: return p

def ask_names(num_players):
    names=[]
    for n in range(num_players):
        name=input(f"Jugador {n+1}, introueix el teu nom: ")
        names.append(name)
    return names

def crearJugadors(player_num:int):
    jugadors=[]
    for i in range(player_num):
        jugadors.append([])
        for j in range(6):
            jugadors[i].append(0)
    names = ask_names(player_num)
    jugadors.append(names)
    return jugadors

def inicialitzarPartida():
    num = demanarJugadors()
    return crearJugadors(num)

def tirarDaus(die_throws:int):
    face = [0,0,0,0,0,0]
    for i in range(die_throws):
        dice_result = random.randint(1, 6)
        face[dice_result-1] += 1
    return face

def jugarPartida(players):
    for i in range(len(players)-1):
        how_many=0
        error = True
        while error:
            try :  how_many = int(input(f"jugador {i+1}, Introdueix de 1 a 18 el numero de daus que vulguis llençar: "))
            except ValueError: print("Introdueix un numero")
            else:
                if how_many in range(1,19): error = False
                else: print("Introdueix un numero entre 1 y 18")
        players[i] = tirarDaus(how_many)
    return players

def formatejaResultats(player):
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
    highest_score=0
    guanyador = None
    for i in range(len(points_array)):
        if points_array[i]>highest_score:
            highest_score=points_array[i]
            guanyador=i
    return guanyador

def avaluarPartida(list_of_dice):
    point = formatejaResultats(list_of_dice)
    winner = avaluarGuanyador(point)
    l = len(list_of_dice)
    if winner is not None:
        print(f"\nel jugador {winner+1} de nom {list_of_dice[l-1][winner]} ha guanyat amb {point[winner]} punts")
    else: print("cap jugador ha guanyat")

def main():
    j = inicialitzarPartida()
    ja = jugarPartida(j)
    avaluarPartida(ja)

if __name__ == "__main__":
    main()