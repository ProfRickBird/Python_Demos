import turtle

def main():

    twidth = int(input("Width of board? "))
    theight = int(input("Height of board? "))
    t = turtle.Pen()
    t.speed(0)
    t.shape("turtle")
    t.pencolor("black")
    t.width(1)
    turtle.screensize(canvwidth=twidth, canvheight=theight, bg="white")
    def up():
        t.forward(25)
    def left():
        t.left(90)
    def right():
        t.right(90)
    def toggledraw():
        if t.isdown():
            t.up()
        else:
            t.down()
    def exitwindow():
        turtle.bye()
    turtle.onkeypress(up,"w")
    turtle.onkeypress(left,"a")
    turtle.onkeypress(right,"d")
    turtle.onkeypress(toggledraw,"p")
    turtle.onkeypress(exitwindow,"q")
    turtle.listen()

main()