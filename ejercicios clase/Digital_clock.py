import time

def format_temps(t):
    if t < 10:
        t="0"+(str(t))
        return t
    else:
        return str(t)

def mostrar_temps(h,m,s):
    hor=format_temps(h)
    minute=format_temps(m)
    sec=format_temps(s)
    print(hor+":"+minute+":"+sec)

hour=0
minutes=0
seconds=0

while True:
    mostrar_temps(hour,minutes,seconds)
    seconds += 1
    time.sleep(1)
    if seconds > 59:
        seconds=0
        minutes+=1
        if minutes > 59:
            minutes=0
            hour+=1
            if hour > 23:
                hour=0