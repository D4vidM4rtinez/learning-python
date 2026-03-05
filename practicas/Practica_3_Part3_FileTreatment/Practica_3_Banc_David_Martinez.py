import GestioFitxers
import platform

def operacio(cap, mod):
    return cap + mod

def preguntar_mostra_capital():
    """
    asks the user if they want to see the current capital
    :return: True if the user wants to see the capital, False otherwise
    """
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
    """
    shows the menu and gets the user's choice
    :return: the chosen option as an integer
    """
    try:
        return int(input("Escull una opcio:\n1- Introduir diners \n2- Extreure diners \n3- Mostrar diners \n4- Sortir del programa \nOpcion: "))
    except ValueError:
        print("Introdueix un numero. Torna a escollir una opció\n")
        return escollir_opcio()

def get_correct_path():
    """
    checks the OS and returns the correct folder and path for the bank file
    :return: the correct type of path according to the OS
    """
    os = platform.system()

    if os == "Windows":
        path = ".\\registre_banc.txt"
    elif os == "Linux":
        path = "./registre_banc.txt"
    return path
def check_file(path):
    """
    checks the existence of the folder and file, creates them if they don't exist
    
    :param folder: the path of the folder where the bank file is stored
    :param path: the path to the bank file
    :return: the current capital in the file, or False if the folder doesn't exist
    """
    exists = GestioFitxers.ComprovarExistencia(".")
    if not exists:
        print("El directori no existeix. abortant el programa.")
    else:
        exists = GestioFitxers.ComprovarExistencia(path)
        if not exists:
            GestioFitxers.CrearFitxer(path)
            GestioFitxers.EscriureFitxer(path, "0")
            return 0
        if exists:
            content = GestioFitxers.LlegirFiter(path)
            content=int(content)
            return content
    return False
def check_and_initialize_file():
    """
    checks and initializes the bank file, returning the current capital or None if failed
    :return: current capital or None"""
    path = get_correct_path()
    capital = check_file(path)
    if capital is False:
        return None
    return capital

def main():
    path = get_correct_path()
    capital = check_file(path)
    if capital is None:
        return False
    if capital is not False:
        program = True
    else:
        return False
    while program:
        try:
            match escollir_opcio():
                case 1:
                    ingreso=int(input("\nIntrodueix la quantitat a ingressar: "))
                    capital = operacio(capital, ingreso)
                    GestioFitxers.EscriureFitxer(get_correct_path(), str(capital))
                    if preguntar_mostra_capital(): mostrar_capital(capital)

                case 2:
                    extraer = int(input("\nIntrodueix la quantitat a extreure: "))
                    if validar_extraccio(extraer, capital):
                        capital -= extraer
                        GestioFitxers.EscriureFitxer(get_correct_path(), str(capital))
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

if __name__ == "__main__":
    main()