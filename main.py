from turtle import Turtle, Screen

from food import Food
from scoreboard import Scoreboard
from snake import Snake
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("   My new game Snake")
screen.tracer(0)
snake = Snake()
food = Food()
scoreboard = Scoreboard()
game_is_on = True


screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.right, "Right")
screen.onkey(snake.left, "Left")

while game_is_on:

    screen.update()
    time.sleep(0.10)
    snake.move()

    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend_segments()
        scoreboard.increase_score()

    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() <  -280:
        snake.reset_snake()
        scoreboard.reset_score()

    for segment in snake.segment[1:]:
       if snake.head.distance(segment) <10:
        snake.reset_snake()
        scoreboard.reset_score()

    # with open("score.txt", mode = "a") as file:
    #     file.write(f" \n Score is: {str(scoreboard.score)}\n High Score is:{str(scoreboard.high_score)} ")

screen.exitonclick()