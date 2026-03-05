def turn_numbers_to_months(number):
    if number == 1:
        return "Enero"
    elif number == 2:
        return "Febrer"
    elif number == 3:
        return "Marzo"
    elif number == 4:
        return "Abril"
    elif number == 5:
        return "Mayo"
    elif number == 6:
        return "Junio"
    elif number == 7:
        return "Julio"
    elif number == 8:
        return "Agosto"
    elif number == 9:
        return "Septiembre"
    elif number == 10:
        return "Octubre"
    elif number == 11:
        return "Noviembre"
    elif number == 12:
        return "Diciembre"
    else:
        raise "Error"
print (turn_numbers_to_months(1))
