import turtle as t
class Scoreboard(t.Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.lscore=0
        self.rscore=0
    def updatescore(self):
        self.clear()
        self.goto(-100,200)
        self.write(self.lscore,align="center",font=("Courier",80,"normal"))
        self.goto(100,200)
        self.write(self.rscore,align="center",font=("Courier",80,"normal"))
    def rs(self):
        self.rscore+=1
        self.updatescore()
    def ls(self):
        self.lscore+=1
        self.updatescore()
