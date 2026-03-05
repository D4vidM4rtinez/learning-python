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

#l'us de la funcio es preguntar per a cuants jugadors es vol simular
def get_player_amount():
    error = True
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
        return int(input("Cuantes persones jugaran?: "))
    except ValueError:
        print("Introdueix un numero valid")
        return get_player_amount()
aixo es recursio, nomes es aqui per que no se utilitzarla be pero vull poder veure com funciona en un futur
faria el mateix que la funcio d'arriba
'''

#l'us de la funcio es comprobar quin ha estat el resultat del tir normal
def what_canasta_normal(points,player,canasta):
    if canasta == "d":
        print("\ncanasta normal del Jugador", player + 1, "es:", canasta, "que val 2 punts")
        points[player]+= 2
    elif canasta == "t":
        print("\ncanasta normal del Jugador", player + 1, "es:", canasta, "que val 3 punts")
        points[player] += 3
    else:
        print("\ncanasta normal del Jugador", player + 1, "es:", canasta, "que val 0 punts")

#l'us de la funcio es comprobar quin ha estat el resultat del tir lliure
def what_canasta_lliure(points,player,canasta):
    if canasta != "z":
        points[player] += 1
        print("canasta lliure del Jugador", player + 1, "es:", canasta, "que val 1 punt")
    else:
        print("canasta lliure del Jugador", player + 1, "es:", canasta, "que val 0 punt")


#l'us de la funcio es mostrar per pantalla els punts del jugador
def print_player_points(player,number):
    print("els punts del Jugador", player + 1, "son: ", number)

player_count = get_player_amount() #demana el numero de jugadors

player_points = []
points_to_win = []

for _ in range(player_count): # afegeix a les arrays 0 per cada jugador i en la respectiva posicio 21 per els punts inicals per guanyar
    player_points.append(0)
    points_to_win.append(21)

i=0
check_if_won = None
canasta_normal=None

while check_if_won!= True:

    if i > player_count-1: #comptador manual, aquest if fa un reset del valor a 0 si supera el numero de jugadors
        i=0
    #es fa un reset de les variables si el bucle continua
    player_canasta = None

    if canasta_normal != True:
        player_canasta = llancarCanastaNormal() #tira la canasta
        what_canasta_normal(player_points,i,player_canasta) #comproba el resultat
        print_player_points(i, player_points[i]) #mostra per pantalla els punts
        canasta_normal = True

    elif (player_canasta != "z") and (player_points[i] != points_to_win[i]):
        player_canasta = llancarCanastaTirLliure() #tira la canasta
        what_canasta_lliure(player_points,i,player_canasta) #comproba el resultat
        print_player_points(i,player_points[i]) #mostra per pantalla els punts

    if player_points[i] == points_to_win[i]: #comproba si el jugador ha guanyat
        print("\nEl J",i+1,"ha guanyat amb", player_points[i], "punts")
        check_if_won = True

    elif player_points[i] > points_to_win[i]: #si el jugador passa la seva puntuacio objectiu afegeix 10 a la puntuacio
        # objectiu i fa un reset a la condicio que fa que la canasta normal s'executi
        print("\nEl J",i+1,"ha passat la puntuacio objectiu:", points_to_win[i], "amb", player_points[i], "punts")
        points_to_win[i] += 10
        print("la nova puntuacio objectiu del J",i+1,"es:", points_to_win[i])
        canasta_normal = None

    elif player_points[i] < points_to_win[i] and player_canasta == "z": #cuan el jugador falla comproba si els seus
    # punts son menors a la seva puntuacio objectiu, si ho son afegeix 1 al comptador fent que passi al torn del seguent
    # jugador i fa un reset a la condicio que fa que la canasta normal s'executi
        canasta_normal = None
        i+=1

