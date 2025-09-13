import turtle
turtle.Screen().bgcolor("lightgreen")
turtle.title("Pentagon")

board = turtle.Turtle()
for i in range (6):
    board.forward(100)
    board.left(60)

turtle.done()