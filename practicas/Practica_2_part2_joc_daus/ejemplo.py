import random
def prueba():
    p=random.randint(1,100)
    return p

list=[]
for _ in range(1,5):
    list.append(prueba())

print(list)