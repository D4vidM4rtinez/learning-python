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
points_to_win_p1=21
points_to_win_p2=21

while (points_player1 != points_to_win_p1) and (points_player2 != points_to_win_p2):
    # les condicions es resetan al principi de cada bucle
    player1_canasta = None
    canasta_normal = None
    while (player1_canasta != "z") and (points_player1 != points_to_win_p1) and (points_player2 != points_to_win_p2):

        if canasta_normal != True:# la condicio es per que el tir normal nomes es executi una vegada cada torn
            player1_canasta = llancarCanastaNormal()
            if player1_canasta == "d":
                print("\nLa canasta normal de J1 es,", player1_canasta, ",que val 2 punts")
                points_player1+=2
            elif player1_canasta == "t":
                print("\nLa canasta normal de J1 es:", player1_canasta, "que val 3 punts")
                points_player1+=3
            else:
                print("\nLa canasta normal de J1 es:", player1_canasta, "que val 0 punts")
            print("els punts del J1 son: ",points_player1)
            canasta_normal=True # fa la condicio de canasta_normal True

        # una vegada passi per canasta normal sempre entrara al elif que fa tirs lliures
        elif (player1_canasta != "z") and (points_player1 != points_to_win_p1) and (points_player2 != points_to_win_p2):
            player1_canasta = llancarCanastaTirLliure()
            if player1_canasta != "z":
                points_player1 += 1
                print("La anasta lliure de J1 es:", player1_canasta,"que val 1 punt")
            else:
                print("La canasta lliure de J1 es:", player1_canasta,"que val 0 punt")
            print("els punts del J1 son: ", points_player1)
    # les condicions es resetan al principi de cada bucle
    player2_canasta = None
    canasta_normal = None
    while (player2_canasta != "z") and (points_player1 != points_to_win_p1) and (points_player2 != points_to_win_p2):

        if canasta_normal != True:# la condicio es per que el tir normal nomes es executi una vegada cada torn
            player2_canasta = llancarCanastaNormal()
            if player2_canasta == "d":
                print("\ncanasta normal de J2 es:", player2_canasta,"que val 2 punts")
                points_player2 += 2
            elif player2_canasta == "t":
                print("\ncanasta normal de J2 es:", player2_canasta, "que val 3 punts")
                points_player2 += 3
            else:
                print("\ncanasta normal de J2 es:", player2_canasta, "que val 0 punts")
            print("els punts del J2 son: ", points_player2)
            canasta_normal = True # fa la condicio de canasta_normal True

        # una vegada passi per canasta normal sempre entrara al elif que fa tirs lliures
        elif (player2_canasta != "z") and (points_player1 != points_to_win_p1) and (points_player2 != points_to_win_p2):
            player2_canasta = llancarCanastaTirLliure()
            if player2_canasta != "z":
                points_player2 += 1
                print("canasta lliure de J2 es:", player2_canasta,"que val 1 punt")
            else:
                print("canasta lliure de J2 es:", player2_canasta,"que val 0 punt")
            print("els punts del J2 son: ", points_player2)

    if points_player1 == points_to_win_p1: # mira si el jugador 1 ha guanyat
        print("\nEl J1 ha guanyat amb",points_player1,"punts")

    elif points_player2 == points_to_win_p2:# mira si el jugador 2 ha guanyat
        print("\nEl J2 ha guanyat amb",points_player2,"punts")

    elif points_player1 > points_to_win_p1:# mira si el jugador 1 ha superat els seus punts objectiu i afegeix 10 en cas de que si
        print("\nEl J1 ha passat la puntuacio objectiu:",points_to_win_p1,"amb",points_player1,"punts")
        points_to_win_p1 +=10
        print("la nova puntuacio objectiu del J1 es:",points_to_win_p1)

    elif points_player2 > points_to_win_p2:# mira si el jugador 2 ha superat els seus punts objectiu i afegeix 10 en cas de que si
        print("\nEl J2 ha passat la puntuacio objectiu:", points_to_win_p2, "amb", points_player2, "punts")
        points_to_win_p2 += 10
        print("la nova puntuacio objectiu del J2 es:", points_to_win_p2)