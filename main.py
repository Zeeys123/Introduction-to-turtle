import turtle

screen=turtle.Screen()

screen.setup(width=800,height=600)

screen.bgcolor("white")

pen=turtle.Turtle()
pen.color("Lavender")
pen.pensize(3)
pen.speed(3)

sides=int(input("Enter the number of sides;"))
length=int(input("Enter the length;"))

angle=360/sides

for i in range(sides):
    pen.forward(length)
    pen.left(angle)

turtle.done()

