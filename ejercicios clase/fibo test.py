def fibonacci() :
    x=1
    fibo=[]
    divisor = False

    while divisor != True:
        try:
            num = fibo[x] + fibo[x-1]
            fibo.append(num)
            if num % 2 == 0 and num % 3 == 0:
                divisor = True
            x += 1
        except IndexError:
            fibo.append(1)

    print(fibo)

def sumatori():
    numA = int(input("numero: "))
    numB = int(input("numero2: "))
    result = 0
    if numA == numB:
        result = numA
    elif numA < numB:
        for x in range (numA, numB+1):
            result += x
    elif numA > numB:
        for x in range(numB, numA+1):
            result += x
    print("el sumatori entre",numA,"i",numB,"es",result)

fibonacci()
sumatori()