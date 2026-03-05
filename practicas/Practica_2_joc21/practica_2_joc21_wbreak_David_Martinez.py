import random
# AQUESTA FUNCIÓ L'HEU D'UTILITZAR PER FER ELS LLANÇAMENTS DE CANASTA NORMALS (DE 2 O 3 PUNTS)
def llancarCanastaNormal():
    numero = random.randint(0,2)

    if numero == 0:
        return 'z'
    elif numero == 1:
        return 'd'
    else:
        return 't'

# AQUESTA FUNCIÓ L'HEU D'UTILITZAR PER FER ELS LLANÇAMENTS DE TIR LLIURES (UN PUNT NOMÉS)
def llancarCanastaTirLliure():
    numero = random.randint(0, 1)

    if numero == 0:
        return 'z'
    else:
        return 'u'

# CODIFIQUEU LA PRÀCTICA A PARTIR D'AQUÍ. NO MODIFIQUEU CAP DE LES LÍNIES PRÈVIES

def get_player_amount():
    error=True
    while error:
        try:
            player_amount = int(input("Cuantes persones jugaran?: "))
            error=False
            return player_amount
        except ValueError:
            print("Introdueix un numero valid")

''' 
def get_player_amount():
    try:
        return int(input("How many players should be in the game? "))
    except ValueError:
        print("Enter a valid integer")
        return get_player_amount()
'''
def print_player_points(player,number):
    print("els punts del J",player+1," son: ", number)

def print_player_win(player,number):
    print("El J",player+1,"ha guanyat amb", number,"punts.")

player_count = get_player_amount()

player_points = []
points_to_win = []

for i in range(player_count):
    player_points.append(0)
    points_to_win.append(21)
stop=False
while stop == False:

    for i in range(player_count):
        player_canasta = None
        canasta_normal = None
        while (player_canasta != "z") and (player_points[i] != points_to_win[i]):
            if canasta_normal != True:
                player_canasta = llancarCanastaNormal()
                if player_canasta == "d":
                    print("\ncanasta normal del Jugador",i+1,"es:", player_canasta, "que val 2 punts")
                    player_points[i] += 2
                elif player_canasta == "t":
                    print("\ncanasta normal del Jugador",i+1,"es:", player_canasta, "que val 3 punts")
                    player_points[i] += 3
                else:
                    print("\ncanasta normal del Jugador",i+1,"es:", player_canasta, "que val 0 punts")
                print("els punts del Jugador",i+1,"son: ", player_points[i])
                canasta_normal = True
            elif (player_canasta != "z") and (player_points[i] != points_to_win[i]):
                player_canasta = llancarCanastaTirLliure()
                if player_canasta != "z":
                    player_points[i] += 1
                    print("canasta lliure del",i+1,"es:", player_canasta, "que val 1 punt")
                else:
                    print("canasta lliure del Jugador",i+1,"es:", player_canasta, "que val 0 punt")
                print("els punts del Jugador",i+1,"son: ", player_points[i])

        if player_points[i] == points_to_win[i]:
            print("\nEl J",i+1,"ha guanyat amb", player_points[i], "punts")
            stop = True
            break

        elif player_points[i] > points_to_win[i]:
            print("\nEl J",i+1,"ha passat la puntuacio objectiu:", points_to_win[i], "amb", player_points[i], "punts")
            points_to_win[i] += 10
            print("la nova puntuacio objectiu del J",i+1,"es:", points_to_win[i])