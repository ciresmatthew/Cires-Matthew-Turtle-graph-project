
# CMP 131 - Turtle Graphics Project 3
# Team name: Candy Builders
# Group members: Matthew Cires
# Date: 12/11/2026
# House name and theme: Candy Cottage
# Wall color: Pink
# Roof color: Purple

import turtle


# Draw a filled square using the supplied size and color.
def draw_house(size, color):
    turtle.color(color)
    turtle.begin_fill()

    for side in range(4):
        turtle.forward(size)
        turtle.left(90)

    turtle.end_fill()


# Draw a filled triangle using the supplied size and color.
def draw_roof(size, color):
    turtle.color(color)
    turtle.begin_fill()

    for side in range(3):
        turtle.forward(size)
        turtle.left(120)

    turtle.end_fill()


# STAGE 1 - Choose colors.
wall_color = "pink"
roof_color = "purple"
turtle.bgcolor("lightblue")
turtle.speed(3)

# STAGE 2 - Draw the walls.
turtle.penup()
turtle.goto(-100, -100)
turtle.setheading(0)
turtle.pendown()
draw_house(150, wall_color)

# STAGE 3 - Draw the roof.
turtle.penup()
turtle.goto(-100, 50)
turtle.setheading(0)
turtle.pendown()
draw_roof(150, roof_color)

# STAGE 4 - Add the house name.
turtle.penup()
turtle.goto(-25, -35)
turtle.color("black")
turtle.write("Candy Cottage", align="center",
             font=("Arial", 14, "bold"))

# Finish the drawing.
turtle.hideturtle()
turtle.done()
