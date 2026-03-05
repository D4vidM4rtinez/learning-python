# intended use to print products and prices together when referenced, makes prices not print if product is "NA"
def print_products_with_price(products, prices):
#    global precios, productos
    for p in range (5):
        for t in range (6):
            print (products[p][t],end=";")
            if not (products [p][t] == "NA"):
                    print ("-",prices[p][t],"€", end=";")
 #       for _ in range(1):
        print (end="\n")


#simply product and prices list
productos: list = []
precios: list = []

#intended to make both lists automatically
for i in range (5):
    productos.append ([])
    precios.append ([])
    for _ in range (6):
        productos[i].append ("NA")
        precios[i].append (0)
productos[0][0] = "portatil"
#calls back the function intended to print products and prices together
program = True
edit_list = False
show = False
while program:

    (print_products_with_price(productos, precios))
    ask_to_show=input("Vols veure un producte i el seu preu en especific? Si/No: ").lower()
    if (ask_to_show == "si") or (ask_to_show == "s"):
        show = True
        while show:
            show_product_line = int(input("Introdueix de 0 a 4 la fila de la llista que vols veure: "))
            if show_product_line in range (5):
                show_product_column = int(input("introdueix de 0 a 7 la posicio  del producte en la fila : "))
                if show_product_column in range (6):
                    print (productos[show_product_line][show_product_column],"-", precios[show_product_line][show_product_column])
                    break
                elif show_product_column not in range (6):
                    print("introdueix una posicio valida")
            elif show_product_line not in range(5):
                print("introdueix una posicio valida")
    # intends to make a while loop to keep editing the list as much as you need before
    # the program asks if you wish to terminate it
#    edit_list = input("Desitges editar la llista? Si/No: ").lower()
#    if (edit_list == "si") or (edit_list == "s"):
#        edit_list = True
#        while edit_list:
#            edit_product = input("Introdueix la posicio en la llista del producte que vols editar: ")
#            edit_price = int(input ("Introdueix el preu del producte: "))

    terminate_program=None
    while terminate_program not in ("s", "si", "n", "no"):
        terminate_program = input("Vols tancar el programa? Si/No: ").lower()
        if terminate_program in ("n", "no"):
            break
        elif terminate_program in ("s", "si"):
            program = False
            break