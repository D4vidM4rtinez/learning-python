
def primer_num():
    try:
        return int(input("Introdueix un numero: "))
    except ValueError:
        print("El numero ingresat no es valid")
        return primer_num()

def segundo_num():
    try:
        return int(input("Introdueix el numero a mirar si es una permutacio: "))
    except ValueError:
        print("El numero ingresat no es valid")
        return segundo_num()

def check_permutations(perm):
    for p in perm:
        if p != 0:
            return False
    return True


number1 = primer_num()
number2 = segundo_num()
numero_permutacio = number2

permutacio = [0]*10

while number1 !=0 or number2 !=0:
    last_number = number1 % 10
    permutacio[last_number] += 1
    number1 //= 10

while number2 !=0:
    last_number2 = number2 % 10
    permutacio[last_number2] -= 1
    number2 //= 10

if check_permutations(permutacio):
    print("El numero",numero_permutacio,"es una permutacio")
else:
    print("El numero",numero_permutacio,"no es una permutacio")