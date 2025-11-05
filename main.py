import turtle
turtle.Screen().bgcolor("green")

turtle.Screen().setup(300,400)

board = turtle.Turtle()

board.forward(100)

for i in range(0,3):
    board.right(90)
    board.forward(100)

