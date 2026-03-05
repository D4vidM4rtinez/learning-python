import time
time = int(time.time())
def getnum():
    try:
        n = int(input("Introdueix el numero inicial: "))
        m = int(input("Introdueix el numero final: "))
        return n, m
    except ValueError:
        print("Introdueix un numero")
        return getnum()

def main():
    n1, n2 = getnum()

    if n1 > n2:
        n1, n2 = n2, n1
    try:
        random_num = time % (n2-n1) + n1
        print(f"el numero aleatori entre {n1} i {n2} es: {random_num}")
    except ZeroDivisionError:
        print(f"els numeros introduits no poden ser iguals\n")
        return main()

main()