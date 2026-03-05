def sumatori(n1,n2):
    resultat = 0
    if n1 == n2:
        return n2
    else:
      resultat += sumatori(n1+1, n2) + n1
      return resultat


num1 = int(input("introduce el primer numero: "))
num2 = int(input("introduce el segundo numero: "))
resultat = sumatori(num1, num2)
print(resultat)