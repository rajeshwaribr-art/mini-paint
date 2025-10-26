import turtle

# Setup screen
screen = turtle.Screen()
screen.title("Mini Paint App")
screen.bgcolor("black")

pen = turtle.Turtle()
pen.speed(0)
pen.width(3)

# Default color
pen.color("white")

# Functions for painting
def set_red(): pen.color("red")
def set_blue(): pen.color("blue")
def set_green(): pen.color("green")
def set_black(): pen.color("black")
def set_yellow(): pen.color("yellow")

def clear_screen():
    pen.clear()

def draw(x, y):
    pen.goto(x, y)

# Bind keys to colors
screen.listen()
screen.onkeypress(set_red, "r")
screen.onkeypress(set_blue, "b")
screen.onkeypress(set_green, "g")
screen.onkeypress(set_black, "k")
screen.onkeypress(set_yellow, "y")
screen.onkeypress(clear_screen, "space")

# Mouse dragging to draw
pen.penup()
screen.onscreenclick(lambda x, y: pen.goto(x, y))
pen.pendown()
pen.ondrag(draw)
screen.mainloop()