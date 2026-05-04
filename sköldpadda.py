import turtle
t = turtle.Turtle()
t.shape("turtle")

def meny(t):
    while True:
        print("Välj en form:")
        print("1. Kvadrat")
        print("2. Cirkel")
        print("3. Triangel")
        print("4. Blomma")
        print("Avsluta")
        val = input("Ange ditt val:")
        if val == "1":
            sida = int(input("Hur lång ska sidan vara: "))
            färg = välj_färg()
            kvadrat(t, sida, färg)
        elif val == "2":
            radie = int(input("Hur lång ska radien vara: "))
            färg = välj_färg()
            cirkel(t, radie, färg)
        elif val == "3":
            sida = int(input("Hur lång ska sidan vara: "))
            färg = välj_färg()
            triangel(t, sida, färg)
        elif val == "4":
            sida = int(input("Hur lång ska sidorna vara: "))
            kronblad = int(input("Hur många kronblad ska blomman ha: "))
            färg = välj_färg()
            blomma(t, sida, kronblad, färg)
        elif val == "Avsluta":
            break
        else:
            print("Fel input")

def välj_färg():
    while True:
        print("Välj en färg:")
        print("1. Röd")
        print("2. Grön")
        print("3. Blå")
        print("4. Gul")
        val = input("Ange ditt val:")
        if val == "1":
            return "red"
        elif val == "2":
            return "green"
        elif val == "3":
            return "blue"
        elif val == "4":
            return "yellow"
        else:
            print("Fel input")
def kvadrat(t, sida, färg):
    t.color(färg)
    for i in range(4):
        t.forward(sida)
        t.left(90)
#kvadrat(t, 100)
def cirkel(t,radie, färg):
    t.color(färg)
    t.penup()
    t.pendown()
    t.circle(radie)
#cirkel(t, 50)
def triangel(t, sida, färg):
    t.color(färg)
    for i in range(3):
        t.forward(sida)
        t.left(120)
#triangel(t, 100)
def blomma(t, sida, kronblad, färg):
    t.color(färg)
    for i in range(kronblad):
        t.speed(200)
        kvadrat(t, sida, färg)
        t.left(360/kronblad)
#blomma(t, 50, 27)
meny(t)

turtle.done()
