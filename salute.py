import turtle
import time

# Screen setup
screen = turtle.Screen()
screen.title("Motivational Message for Asad, Samad & Ahmed")
screen.bgcolor("white")
screen.setup(width=1000, height=700)

# Text turtle
text = turtle.Turtle()
text.hideturtle()
text.penup()
text.goto(0, 250)
text.color("#006600")
text.write("Mohsin, Samad aur Ahmed,\njo tum mehnat kar rahay ho\nwoh zaroor rang lae gi.",
           align="center", font=("Arial", 26, "bold"))

# Flower function
def draw_flower(x, y, color):
    flower = turtle.Turtle()
    flower.speed(0)
    flower.penup()
    flower.goto(x, y)
    flower.pendown()
    flower.color(color)
    flower.begin_fill()
    for _ in range(36):
        flower.forward(60)
        flower.left(170)
    flower.end_fill()
    flower.hideturtle()

# Stem function
def draw_stem(x, y):
    stem = turtle.Turtle()
    stem.penup()
    stem.goto(x, y)
    stem.setheading(-90)
    stem.pendown()
    stem.pensize(6)
    stem.color("green")
    stem.forward(100)
    stem.hideturtle()

# Leaf function
def draw_leaf(x, y):
    leaf = turtle.Turtle()
    leaf.penup()
    leaf.goto(x, y)
    leaf.color("darkgreen")
    leaf.begin_fill()
    leaf.circle(20, 90)
    leaf.left(90)
    leaf.circle(20, 90)
    leaf.end_fill()
    leaf.hideturtle()

# Draw bouquet
positions = [(-250, 0), (-150, 30), (-50, 0), (50, 30), (150, 0), (250, 30)]
colors = ["red", "hotpink", "orange", "yellow", "purple", "blue"]

for pos, col in zip(positions, colors):
    draw_flower(pos[0], pos[1], col)
    draw_stem(pos[0]+10, pos[1]-20)
    draw_leaf(pos[0]+10, pos[1]-70)

# Bottom text / sign
sign = turtle.Turtle()
sign.penup()
sign.goto(0, -250)
sign.color("gray")
sign.write("~ Dedicated to Your Hard Work ~", align="center", font=("Arial", 16, "italic"))
sign.hideturtle()

turtle.done()
