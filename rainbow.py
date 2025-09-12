import turtle

sc = turtle.Screen()
pen = turtle.Turtle()

def semi_circle(col, rad, val):
    pen.color(col)
    pen.circle(rad, -180)
    pen.up()
    pen.setpos(val, 0)
    pen.down()
    pen.right(180)

# Colors for rainbow
col = ['violet', 'indigo', 'blue', 'green', 'yellow', 'orange', 'red']

# Setup screen
sc.setup(800, 600)
sc.bgcolor('black')

# Turtle settings
pen.right(90)
pen.width(10)
pen.speed(5)

# Draw 7 semicircles
for i in range(7):
    semi_circle(col[i], 10 * (i + 8), -10 * (i + 1))

def rainbow_text(pen, text, x, y):
    pen.up()
    pen.goto(x,y)  
    pen.setheading(0)
    pen.down()

# Rainbow-colored text
    colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]

    for i, letter in enumerate(text):
        pen.color(colors[i % len(colors)])
        pen.write(letter, align="left", font=("Arial", 36, "bold"))
        pen.forward(40)

# First line
rainbow_text(pen, "Rainbows <3", -100, -50)

# Second line, 
rainbow_text(pen, "Yayyy :)", -100, -150)
pen.hideturtle()
turtle.done()
