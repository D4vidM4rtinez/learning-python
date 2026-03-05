def distancia_levenshtein(s1: str, s2: str):
    """
    the function creates an array of the length of the two strings and compares the words in them the final number
    is the distance between them
    :param s1: the first string to compare
    :param s2: the second string to compare
    :return: the last number of the array to compare the strings (is equal to the distance)
    """
    arr_s1=list(s1)
    arr_s2=list(s2)
    l1=len(arr_s1)
    l2=len(arr_s2)

    # create the array and fill it with 0 to compare the two strings
    compare_array=[]
    for i in range(l1):
        compare_array.append([])
        for j in range(l2):
            compare_array[i].append(0)
    # does the first column and row of the array as it is always the same formula
    for i in range(0,l2):
        compare_array[0][i]=i
    for j in range(0,l1):
        compare_array[j][0]=j

    # goes through the array making calculations on the distance reaching the last position of the array and returning it
    for c in range(1,l1):
        for r in range(1,l2):
            # if the arrays positions are different then gets the minimum of the three positions mentioned and adds 1 to it
            # every 1 added it's a change that would be needed for the strings to be the same
            if arr_s1[c] != arr_s2[r]:
              compare_array[c][r]=min(compare_array[c-1][r], compare_array[c][r-1], compare_array[c-1][r-1])+1
            else:
                compare_array[c][r]=compare_array[c-1][r-1]
    #gets the last position of the array by getting the len of the column and row of the comparing array -1
    return compare_array[l1-1][l2-1]

def ask_for_string():
    """
    asks for two strings and then makes a version of them
    :return: nothing, it prints the result
    """
    word1=(input("introdueix la primera paraula: "))
    word2=(input("introdueix la segona paraula: "))
    word1_m = word1.lower()
    word2_m = word2.lower()
    # distancia_levenshtein is passed with a "." added in front of the words so the first position of the
    # comparing array is always the same and the algorithm can have a controlled start
    cambios = distancia_levenshtein("." + word1_m, "." + word2_m)
    print(f"la distancia entre {word1} y {word2} es de: {cambios}")

if __name__ == "__main__":
    ask_for_string()