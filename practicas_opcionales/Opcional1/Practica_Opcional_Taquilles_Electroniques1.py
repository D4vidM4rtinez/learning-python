# so, an array is a "list" and a 5x6 array is an array that contains 5 other arrays with 6 elements in each array
# (can be interpreted as a table)
array_expression1 = [[None, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5],[0, 1, 2, 3, 4, 5],[0, 1, 2, 3, 4, 5],[0, 1, 2, 3, 4, 5]]
array_expression2= [
    [0, 1, 2, 3, 4, 5],
    [0, 1, 2, 3, 4, 5],
    [0, 1, 2, 3, 4, 5],
    [0, 1, 2, 3, 4, 5],
    [0, 1, 2, 3, 4, 5]]
Products = []
Prices = []

# for i in range (5)
# i=0
# [0,1,2,3,4]
#  i-i-i-i-i
for i in range(5):
    Products.append([])
    Prices.append([])
    for _ in range(6):
        Products[i].append(None)
        Prices[i].append(0)





Program = True
while Program:

# input (products[0][0])
    if not Products[0][0]:
        print ("NA")
    else:
        print (str(Products[0][0])+ "-" + str(Prices[0][0]))

    stop_program = None
    while stop_program != "s":
        stop_program = input("Escriu s per tancar el programa: ").lower()
#    if stop_program=="s": this line is not needed because if "stop_program" is not "s" then it never gets to the next line of code
#    if it never goes to the next line then it never executes "Program = False"
        Program = False