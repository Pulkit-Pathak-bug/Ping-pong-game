import turtle as t
class Paddles(t.Turtle):
    def __init__(self,xy):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(5,1)
        self.penup()
        self.goto(xy)
    def goup(self):
        if self.ycor() < 240:
            self.goto(self.xcor(),self.ycor()+20)
    def godown(self):
        if self.ycor() > -240:
            self.goto(self.xcor(),self.ycor()-20)
