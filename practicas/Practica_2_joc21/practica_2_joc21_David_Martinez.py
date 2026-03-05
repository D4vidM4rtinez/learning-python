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
    error = True
    while error:
        try:
            player_amount = int(input("Cuantes persones jugaran?: "))
            error=False
            return player_amount
        except ValueError:
            print("Introdueix un numero valid")

def what_canasta_normal(points,i,canasta):
    if canasta == "d":
        print("\ncanasta normal del Jugador", i + 1, "es:", canasta, "que val 2 punts")
        points[i]+= 2
    elif canasta == "t":
        print("\ncanasta normal del Jugador", i + 1, "es:", canasta, "que val 3 punts")
        points[i] += 3
    else:
        print("\ncanasta normal del Jugador", i + 1, "es:", canasta, "que val 0 punts")

def what_canasta_lliure(points,i,canasta):
    if canasta != "z":
        points[i] += 1
        print("canasta lliure del Jugador", i + 1, "es:", canasta, "que val 1 punt")
    else:
        print("canasta lliure del Jugador", i + 1, "es:", canasta, "que val 0 punt")

''' 
def get_player_amount():
    try:
        return int(input("Cuantes persones jugaran?: "))
    except ValueError:
        print("Introdueix un numero valid")
        return get_player_amount()
'''

def print_player_points(player,number):
    print("els punts del Jugador", player + 1, "son: ", number)

player_count = get_player_amount()

player_points = []
points_to_win = []

for _ in range(player_count):
    player_points.append(0)
    points_to_win.append(21)

i=0
check_if_won = None
canasta_normal=None

while check_if_won!= True:

    if i > player_count-1:
        i-=player_count

    player_canasta = None

    if canasta_normal != True:
        player_canasta = llancarCanastaNormal()
        what_canasta_normal(player_points,i,player_canasta)
        print_player_points(i, player_points[i])
        canasta_normal = True

    elif (player_canasta != "z") and (player_points[i] != points_to_win[i]):
        player_canasta = llancarCanastaTirLliure()
        what_canasta_lliure(player_points,i,player_canasta)
        print_player_points(i,player_points[i])

    if player_points[i] == points_to_win[i]:
        print("\nEl J",i+1,"ha guanyat amb", player_points[i], "punts")
        check_if_won = True

    elif player_points[i] < points_to_win[i] and player_canasta == "z":
        check_if_won = None
        canasta_normal = None
        i+=1

    elif player_points[i] > points_to_win[i]:
        print("\nEl J",i+1,"ha passat la puntuacio objectiu:", points_to_win[i], "amb", player_points[i], "punts")
        points_to_win[i] += 10
        print("la nova puntuacio objectiu del J",i+1,"es:", points_to_win[i])
        check_if_won = None
        canasta_normal = None
        i+=1