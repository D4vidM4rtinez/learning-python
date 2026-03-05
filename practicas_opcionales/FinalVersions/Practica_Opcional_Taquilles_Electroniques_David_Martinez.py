# function use to print the arrays in a specific pattern
def print_products_with_price(products, prices):
    for o in range (5):
        for n in range (6):
            if products[o][n] != "NA":
                if n !=5:
                    print (products[o][n],"-",prices[o][n],"€", end=";")
                else:
                    print(products[o][n], "-", prices[o][n], "€", end="")
            else:
                if n !=5:
                    print (products[o][n],end=";")
                else:
                    print(products[o][n], end="")
        print (end="\n")
# function use is to ask the user which position in the arrays he wants to affect
def line_and_column_selection():
    line = None
    column = None
    # loop use is to make the try: except: loop so it never has an invalid input once it leaves tge loop
    while line not in range (5):
        try:
            line = (int(input("Introdueix de 1 a 5 la fila de la llista que vols veure/editar/esborrar: "))-1)
            error = False
        except ValueError:
            print("El valor introduit no es valid")
            error = True
        if (error == False) and (line not in range (5)):
            print("introdueix una posicio valida")
    # loop use is to make the try: except: loop so it never has an invalid input once it leaves tge loop
    while column not in range (6):
        try:# starts the try
            column = (int(input("introdueix de 1 a 6 la posicio del producte en la columna que vols veure/editar/esborrar: "))-1)
            error = False
        except ValueError:# checks for any errors and executes if it finds any
            print("El valor introduit no es valid")
            error = True
        if (error == False) and (column not in range(6)):
            print("introdueix una posicio valida")
    return line,column

productos: list = []
precios: list = []
#loop to make the list automatic
for i in range (5):
    productos.append ([])
    precios.append ([])
    for _ in range (6):
        productos[i].append ("NA")
        precios[i].append (0)
#doesn't affect the code just here to easily test the bubble sort
productos[0][0] = "portatil"
precios[0][0] = 155.0
productos[1][0] = "raton"
precios[1][0] = 20.0
productos[3][0] = "torre"
precios[3][0] = 200.99
productos[0][1] = "prueba1"
precios[0][1] = 1500.0
productos[3][1] = "prueba2"
precios[3][1] = 3500.0

program=True
while program:
    selector = None
    tryloop=True
    while tryloop:
        try:
            selector=int(input("Vols:\n1. veure el llistat sencer \n2. veure un producte i preu especifics \n3. modificar un producte i el preu asociat \n4. modificar el preu d'un producte \n5. eliminar un producte \n6. mostrar tots els productes, els seus preus ordenats i el total \n7. sortir del programa \nIntrodueix el numero de la opcio que vulguis utilitzar: "))
            tryloop=False
        except ValueError:
            print("\nEl valor introduit no es valid\n")
    match selector:
        case 1: #shows the two arrays
            print_products_with_price(productos, precios)

        case 2:#shows a specific part of the arrays
            show_line, show_column = line_and_column_selection()
            print(productos[show_line][show_column], "-",precios[show_line][show_column], "€", ";")

        case 3: #modifies the product and price array
            modify_line, modify_column = line_and_column_selection()
            modify_product = input ("introdueix la modificacio del producte: ")
            productos[modify_line][modify_column] = modify_product

            tryloop=True # make the try:except: infinite untill no error happens
            while tryloop:
                try:
                    modify_price = float(input ("introdueix la modificacion del preu del producte: "))
                    precios[modify_line][modify_column] = modify_price
                    tryloop=False
                except ValueError:
                    print("\nEl valor introduit no es valid\n")

        case 4: #modifies the price array but only if a product is not "NA"
            modify_price_line, modify_price_column = line_and_column_selection()
            if productos[modify_price_line][modify_price_column] != "NA":
                tryloop = True# make the try:except: infinite untill no error happens
                while tryloop:
                    try:
                        modify_price = float(input("Introdueix el canvi de preu del producte: "))
                        precios[modify_price_line][modify_price_column] = modify_price
                        tryloop = False
                    except ValueError:
                        print("\nEl valor introduit no es valid\n")
            else:
                print("No es pot modificar el preu ja que aquesta posicio no te cap producte asociat.\n")

        case 5: #eliminates a product and sets the price to 0 unless there is no product to eliminate
            eliminate_line, eliminate_column = line_and_column_selection()
            if precios[eliminate_line][eliminate_column]!="NA":
                productos[eliminate_line][eliminate_column] = "NA"
                precios[eliminate_line][eliminate_column] = 0
            else:
                print("No es pot eliminar ja que aquesta posicio no te cap producte associat.\n")

        case 6: #uses bubble sort to order from less price to more and display it to the user with a total price
            total=0

            flat_precios=[]
            flat_productos=[]

            for i in range(5): # loop to make the 2d arrays into a new 1d that only includes the product and price
            # that are not "NA"
                for j in range(6):
                    if productos[i][j]!="NA":
                        flat_precios.append(precios[i][j])
                        flat_productos.append(productos[i][j])
            #print(flat_productos,flat_precios)
            l =len(flat_precios)
            swapped=True
            while swapped:
                swapped=False
                for c in range (l-1): # bubble sort algorithm, works by checking if a number is bigger and if it is moves it
                    if flat_precios[c] > flat_precios[c+1]:
                        flat_precios[c], flat_precios[c+1] = flat_precios[c+1], flat_precios[c]
                        flat_productos[c], flat_productos[c+1] = flat_productos[c+1], flat_productos[c]
                        swapped=True
                    #print(flat_productos, flat_precios)

            for p in range (l):# prints the sorted array and the total
                    print(flat_productos[p], "-", flat_precios[p], "€")
                    total += flat_precios[p]
            print("TOTAL","-",total,"€")

        case 7:# terminates the program
            program = False
        case _ :
            print("\nItrodueix un numero entre 1 i 7\n")