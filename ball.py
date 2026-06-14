import turtle as t
class Ball(t.Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.penup()
        self.xmove=10
        self.ymove=10
    def move(self):
        x=self.xcor()+self.xmove
        y=self.ycor()+self.ymove
        self.goto(x,y)
    def bounceupper(self):
        self.ymove*=-1
    def bouncepaddle(self):
        self.xmove*=-1
    def resetpos(self):
        self.goto(0,0)
        self.bouncepaddle()
