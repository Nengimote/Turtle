import turtle
turtle.Screen().bgcolor("Yellow")
turtle.title("Star")

star = turtle.Turtle()
for i in range(3):
    star.forward(100)
    star.left(120)
star.penup()
star.right(90)
star.backward(50)
star.right(90)
star.pendown()

for i in range(3):
    star.backward(100)
    star.right(120)
turtle.done()