import turtle as t
import paddle as p
import time as m
import ball as b
import scoreboard as s
score=s.Scoreboard()
scr=t.Screen()
scr.bgcolor("black")
scr.setup(800,600)
scr.title("pong")
scr.tracer(0)
paddle=p.Paddles((350,0))
paddle1=p.Paddles((-350,0))
ball= b.Ball()
scr.listen()
scr.onkeypress(paddle.goup,"Up")
scr.onkeypress(paddle.godown,"Down")
scr.onkeypress(paddle1.goup,"w")
scr.onkeypress(paddle1.godown,"s")

gameon=True
while gameon:
    m.sleep(0.05)
    scr.update()
    ball.move()
    if ball.ycor()>280 or ball.ycor()<-280:
        ball.bounceupper()
    if ball.distance(paddle)<50 and ball.xcor()>320:
        ball.bouncepaddle()
    if ball.distance(paddle1)<50 and ball.xcor()<-320:
        ball.bouncepaddle()
    if ball.xcor()>380:
        ball.resetpos()
        score.ls()
    if ball.xcor()<-380:
        ball.goto(0,0)
        ball.bouncepaddle()
        score.rs()


scr.exitonclick()