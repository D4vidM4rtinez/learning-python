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

points_player1=0
points_player2=0

while (points_player1 < 21) and (points_player2 < 21):
#les condicions es resetan al principi de cada bucle
    player1_canasta = None
    canasta_normal = None
    while (player1_canasta != "z") and (points_player1<21) and (points_player2 < 21):

        if canasta_normal != True:# la condicio es per que el tir normal nomes es executi una vegada cada torn
            player1_canasta = llancarCanastaNormal()
            if player1_canasta != "z":
                points_player1+=2
                print("canasta normal de J1 es: ", player1_canasta, "val 2 punts")
            else:
                print("canasta normal de J1 es: ", player1_canasta, "val 0 punts")
            print("els punts del J1 son: ",points_player1)
            canasta_normal=True# fa la condicio de canasta_normal True
        #una vegada passi per canasta normal sempre entrara al elif que fa tirs lliures
        elif (points_player1<21) and (points_player2 < 21) and (player1_canasta != "z"):
            player1_canasta = llancarCanastaTirLliure()
            print("canasta lliure de J1 es: ",player1_canasta,"val 1 punt")
            if player1_canasta != "z":
                points_player1 += 1
            print("els punts del J1 son: ", points_player1)

    player2_canasta = None
    canasta_normal = None
    # un while per el torn del jugador 2
    while (player2_canasta != "z") and (points_player1 < 21) and (points_player2 < 21):

        if canasta_normal != True:# la condicio es per que el tir normal nomes es executi una vegada cada torn
            player2_canasta = llancarCanastaNormal()
            print("canasta normal de J2 es: ", player2_canasta)
            if player2_canasta != "z":
                print("canasta normal de J2 es: ", player2_canasta,"val 2 punts")
                points_player2 += 2
            else:
                print("canasta normal de J1 es: ", player1_canasta, "val 0 punts")
            print("els punts del J2 son: ", points_player2)
            canasta_normal = True
        #una vegada passi per canasta normal sempre entrara al elif que fa tirs lliures
        elif (points_player1 < 21) and (points_player2 < 21) and (player2_canasta != "z"):
            player2_canasta = llancarCanastaTirLliure()
            print("canasta lliure de J2 es: ", player2_canasta)
            if player2_canasta != "z":
                points_player2 += 1
            print("els punts del J2 son: ", points_player2)

    # mira si el jugador 1 ha guanyat
    if points_player1 >= 21:
        print("El J1 ha guanyat amb",points_player1,"punts")

    # mira si el jugador 2 ha guanyat
    elif points_player2 >= 21:
        print("El J2 ha guanyat amb",points_player2,"punts")