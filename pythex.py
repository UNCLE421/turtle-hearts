import turtle
import random                    

t = turtle.Turtle()
t.speed(15)                      
t.pensize(8)
t.background_color = "black"
turtle.bgcolor("black")


def heart():
    t.setheading(0)                
    t.begin_fill()
    t.fillcolor("red")

    t.left(40)
    t.forward(30)
    t.right(40)
    t.forward(30)
    t.right(40)
    t.forward(60)
    t.right(40)
    t.forward(30)
    t.right(40)
    t.forward(120)
    t.right(90)
    t.forward(120)
    t.right(40)
    t.forward(30)
    t.right(40)
    t.forward(60)
    t.right(40)
    t.forward(30)
    t.right(40)
    t.forward(30)

    t.end_fill()

for i in range(50):                # NEW: repeat 50 times
    t.penup()
    t.goto(random.randint(-300, 300), random.randint(-250, 250))
    t.pendown()
    heart()

turtle.done()