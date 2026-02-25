
import random
import turtle 

t = turtle.Turtle()
directions = [0, 90, 180, 270]

for i in range(50):
    t.setheading(random.choice(directions))
    t.forward(20)
