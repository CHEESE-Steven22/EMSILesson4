import turtle
import random

# Set up the screen window
window = turtle.Screen()

# Create a visible turtle object
my_turtle = turtle.Turtle()
my_turtle.shape("turtle")
my_turtle.shapesize(4)
my_turtle.color("CadetBlue1")
my_turtle.pendown()

counter = 0


def click_handler(x=0, y=0):
    global counter
    colors = ["red", "blue", "green", "yellow", "orange", "purple", "pink"]
    my_turtle.color(random.choice(colors))
    my_turtle.right(45)
    my_turtle.forward(50)
    counter += 1
    if counter<80:
        window.ontimer(click_handler, 500)

my_turtle.onclick(click_handler)

# Keep the window open and listening for events
window.mainloop()
