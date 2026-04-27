import turtle
t = turtle.Turtle()
t.shape("turtle")

#def meny()

def kvadrat(t, sida):
    for i in range(4):
        t.forward(sida)
        t.left(90)
kvadrat(t, 100)
def cirkel(t,radie):
    t.circle(radie)
cirkel(t, 50)
def triangel(t, sida):
    for i in range(3):
        t.forward(sida)
        t.left(120)
triangel(t, 100)
def blomma(t, sida, kronblad):
    for i in range(kronblad):
        t.speed(200)
        kvadrat(t, sida)
        t.left(360/kronblad)
blomma(t, 50, 27)

turtle.done()
