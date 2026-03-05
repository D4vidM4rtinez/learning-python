def distancia_levenshtein(s1: str, s2: str):
    arr_s1=list(s1)
    arr_s2=list(s2)
    alfabeto=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
    l1=len(arr_s1)
    l2=len(arr_s2)
    change=0
    if l1 == l2:
        for i in range(l1+1):
            if arr_s1[i] != arr_s2[i]:
                for j in range(len(alfabeto)):
                    if alfabeto[j] == arr_s2[i]:
                        arr_s1[i] = alfabeto[j]
                        change+=1
    elif l1 > l2:
        diferencia=l1-l2
        for _ in range(diferencia):
            arr_s2.append("1")
        for i in range(l1+1):
            if arr_s1[i] != arr_s2[i]:
                for j in range(len(alfabeto)):
                    if alfabeto[j] == arr_s2[i]:
                        arr_s1[i] = alfabeto[j]
                        change += 1
    elif l1 < l2:
        diferencia=l2-l1
        for _ in range(diferencia):
            arr_s1.append("1")
        for i in range(l1+1):
            if arr_s1[i] != arr_s2[i]:
                for j in range(len(alfabeto)):
                    if alfabeto[j] == arr_s2[i]:
                        arr_s1[i] = alfabeto[j]
                        change += 1
    print(arr_s1)
    print(arr_s2)
    return change


word1=None
word2=None
error = True
while error:
    try:
        word1=(str(input("introdueix la primera paraula: ")))
        error = False
    except ValueError:
        error = True
        print("Introdueix una paraula")

    try:
        word2=(str(input("introdueix la segona paraula: ")))
        error = False
    except ValueError:
        error = True
        print("Introdueix una paraula")

word1_m=word1.lower()
word2_m=word2.lower()
cambios=distancia_levenshtein(word1_m,word2_m)
print(word1)
print(word2)
print("la distancia entre",word1,"y la distancia entre",word2,"es de",cambios)