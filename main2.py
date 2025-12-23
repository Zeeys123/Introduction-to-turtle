import turtle

screen=turtle.Screen()
screen.setup(800,600)
screen.bgcolor("black")

pen=turtle.Turtle
pen.pensize(0)
pen.speed(2)

colors=["red","purple","orange","blue","peach","teal"]

distance=10

for i in range(60):
    pen.color(colors[i%len(colors)])
    pen.forward(distance)
    pen.right(30)
    distance+=5

turtle.done()
