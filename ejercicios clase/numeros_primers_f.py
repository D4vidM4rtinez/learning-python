
def get_num():
    try: return int(input("Introdueix la cuantitat de numeros primers a provar: "))
    except ValueError: return get_num()

def is_prime(num):
    for x in range(2, num):
        if x % num == 0:
            return False
    return True

def make_prime_arr(how_many_prime):
    arr = []
    check_num = 2
    while len(arr) < how_many_prime:
        prime = is_prime(check_num)
        if prime:
            arr.append(check_num)
        check_num += 1
    return arr

def show_results(lis_of_primes):
    for x in lis_of_primes:
        print(f"un numero primer es: {x}")

if __name__ == "__main__":
    how_many = get_num()
    show_results(make_prime_arr(how_many))