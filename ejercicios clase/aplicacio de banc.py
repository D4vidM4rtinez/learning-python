def operacio(cap, mod):
    return cap + mod

def preguntar_mostra_capital():
    m = input("vols veure el capital actual? (s/n)").lower()
    if m == "s": return True
    else: return False

def mostrar_capital(cap):
    print(f"Tens {cap} euros al banc\n")

def validar_extraccio(ext, cap):
    if ext <= cap:
        return True
    else:
        return False

def escollir_opcio():
    try:
        return int(input("Escull una opcio:\n1- Introduir diners \n2- Extreure diners \n3- Mostrar diners \n4- Sortir del programa \nOpcion: "))
    except ValueError:
        print("Introdueix un numero. Torna a escollir una opció\n")
        return escollir_opcio()

def main():
    capital = 100
    program = True
    while program:
        try:
            match escollir_opcio():
                case 1:
                    ingreso=int(input("\nIntrodueix la quantitat a ingressar: "))
                    capital = operacio(capital, ingreso)
                    if preguntar_mostra_capital(): mostrar_capital(capital)

                case 2:
                    extraer = int(input("\nIntrodueix la quantitat a extreure: "))
                    if validar_extraccio(extraer, capital):
                        capital -= extraer
                        if preguntar_mostra_capital(): mostrar_capital(capital)
                    else:
                        print("\nNo pots extreure més diners dels que tens\n")

                case 3:
                    mostrar_capital(capital)

                case 4:
                    print("\nFins aviat!")
                    program = False

                case _:
                    print("La opcio escollida no es valida")

        except ValueError:
            print("Introdueix un numero.")

main()