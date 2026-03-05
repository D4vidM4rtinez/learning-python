import os

def LlegirFiter(path):
    f = open (path, "r")
    contingut = f.read()
    f.close()
    return contingut

def EscriureFitxer(path, contingut):
    f = open (path, "w")
    f.write(contingut)
    f.close()

def ComprovarExistencia(path):
    return os.path.exists(path)

def CrearFitxer(path):
    f = open (path, "w")
    f.close()
    return ComprovarExistencia(path)