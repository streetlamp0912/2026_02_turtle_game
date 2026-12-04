import turtle

screen = turtle.Screen()
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()

# ----------------------------------------------------------

LETTERS = "ABCDEFGHIJKLMNOPQRS"


def to_xy(row, col):
    x = -252 + col * 28
    y = -252 + row * 28
    return x, y


def to_rowcol(x, y):
    col = int((x + 252) / 28 + 0.5)
    row = int((y + 252) / 28 + 0.5)
    if x < -266 or y < -266 or col > 18 or row > 18:
        return None
    return row, col

# ----------------------------------------------------------

def line(r1, c1, r2, c2):
    x1, y1 = to_xy(r1, c1)
    x2, y2 = to_xy(r2, c2)
    pen.goto(x1, y1)
    pen.pendown()
    pen.goto(x2, y2)
    pen.penup()

def draw_board():
    font = ("Arial", 11, "normal")
    for i in range(19):
        line(i, 0, i, 18)
        line(0, i, 18, i)

        x, y = to_xy(0, i)
        pen.goto(x, y - 28)
        pen.write(LETTERS[i], align="center", font=font)

        x, y = to_xy(i, 0)
        pen.goto(x - 32, y - 6)
        pen.write(str(i + 1), align="center", font=font)


def draw_stone(row, col, black):
    x, y = to_xy(row, col)
    pen.goto(x, y)
    if black:
        pen.dot(24, "black")
    else:
        pen.dot(26, "black")
        pen.dot(24, "white")

# ----------------------------------------------------------

board = [[None] * 19 for _ in range(19)]

black = True

def show_turn():

    if black:
        print("흑 차례")
    else:
        print("백 차례")


def on_click(x, y):
    global black
    pos = to_rowcol(x, y)
    if pos is None or board[pos[0]][pos[1]] is not None:
        return
    row, col = pos
    board[row][col] = black
    draw_stone(row, col, black) 
    screen.update()
    black = not black
    show_turn()


draw_board()
screen.update()
show_turn()
screen.onclick(on_click)
turtle.done()
