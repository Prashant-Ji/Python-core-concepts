Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> import turtle
>>> t = turtle.Turtle()
>>> list1 = ["purple", "red", "orange", "green", "blue"]
>>> for i in range(150):
...     t.color(list1[i%5])
...     t.pensize(i/10+1)
...     t.forward(i)
