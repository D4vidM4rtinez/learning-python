def select_oper(choice:int):
    match choice:
        case 1:
            sumatori()
        case 2:
            n_prime()
        case 3:
            fibo_sequence()
        case 4:
            lucas_sequence()

def ask_int():
    """
    asks for an int of the user, after it has passed the try except validation it gets returned
    """
    try: return int(input("Introdueix un numero: "))
    except ValueError: return ask_int()

def show_arr(arr:list):
    """
    prints an array in the desired way
    
    :param arr: can be any array of the calculator process
    :type arr: list
    """
    print("els resultats son: ", end="")
    for x in range(len(arr)):
        if x == len(arr)-1:
            print(f"{arr[x]}")
        else:
            print(f"{arr[x]}, ", end="")

def make_frequence_arr(frequence:list, num:int):
    """
    function makes the fibonacci and Lucas arrays 
    
    :param frequence: the starting array, it can be the lucas or fibonacci frequence
    :type frequence: list
    :param num: its the times it has to make the calculations
    :type num: int
    """
    for x in range(len(frequence), num):
        nextInt = frequence[x-1] + frequence[x-2]
        frequence.append(nextInt)
    return frequence

# starts sumatori logic
def calc_sumatori(num1:int, num2:int):
    """
    calculates a sumatori between 2 numbers
    
    :param num1: the number from which it starts
    :type num1: int
    :param num2: the number it ends on
    :type num2: int
    """
    resultat = 0
    for x in range(num1, num2+1):
        resultat += x
    return resultat
def show_sumatori(num1:int, num2:int, result:int):
    """
    prints the results of the sumatori
    
    :param num1: the starting number
    :type num1: int
    :param num2: the finishing number
    :type num2: int
    :param result: the result of the sumatori
    :type result: int
    """
    print(f"el resultat del sumatori entre {num1} i {num2} es {result}")
def sumatori():
    """
    asks fot the ints and then checks if it needs to change order, then calls the function to make the sumatori and show it
    """
    print("\ninici del Sumatori")
    num1 = ask_int()
    num2 = ask_int()
    if num1 > num2:
        changenum = num2
        num2 = num1
        num1 = changenum    
    res = calc_sumatori(num1, num2)
    show_sumatori(num1, num2, res)

# start of prime numbers logic
def is_prime(num:int):
    """
    checks if a given number is a prime number
    
    :param num: the number it needs to check
    :type num: int
    """
    for x in range(2, num):
        if num % x  == 0:
            return False
    return True
def make_prime_arr(how_many_prime:int):
    """
    generates an array of prime numbers 
    
    :param how_many_prime: the desired lenght of the array
    :type how_many_prime: int
    """
    arr = []
    check_num = 2
    while len(arr) < how_many_prime:
        prime = is_prime(check_num)
        if prime:
            arr.append(check_num)
        check_num += 1
    return arr
def n_prime():
    """
    groups the necesary functions in the correct order to show the user the prime numbers, its easier to call this way
    """
    print("\ninici del calculs de numeros primers")
    prime_arr = make_prime_arr(ask_int())
    show_arr(prime_arr)

# start of fibonacci logic
def fibo_sequence():
    """
    starts the fibo array and calls the necesary functions to show the user the fibonacci sequence, its easier to call this way
    """
    fibo_arr = [0, 1]
    print("\ninici de la sequencia de fibonacci")
    num = ask_int()
    if num > 2:
        fibo_arr = make_frequence_arr(fibo_arr, num)
    show_arr(fibo_arr)

# start of lucas logic
def lucas_sequence():
    """
    starts the Lucas array and calls the necesary functions to show the user the Lucas sequence, its easier to call this way
    """
    lucas_arr = [2,1]
    print("\ninici de la frequencia de lucas")
    num = ask_int()
    if num > 2:
        lucas_arr = make_frequence_arr(lucas_arr, num)
    show_arr(lucas_arr)


if __name__=="__main__":
    print(f"Introdueix la teva eleccio entre\n 1. sumatori entre 2 numeros\n 2. cuantitat de numeros primers\n 3. cuantitats de numeros sequencia Fibonacci\n 4. cuantitat e numeros sequencia Lucas")
    choice = ask_int()
    while choice > 4 or choice < 1:
        print("escull una opcio entre 1 i 4")
        choice = ask_int()
    select_oper(choice)