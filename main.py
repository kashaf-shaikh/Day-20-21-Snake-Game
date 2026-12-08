from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import ScoreBoard
import time

screen = Screen()
screen.setup(width = 600, height = 600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)
#TODO 1: Create a Snake Body.
snake = Snake()

#TODO 4: Generate a food On random Positions.
food = Food()

#TODO 5: Create a ScoreBoard.
scoreboard = ScoreBoard()

#TODO 3: Control Snake With KeyStrokes.
screen.listen()
screen.onkey(snake.up,key = "Up")
screen.onkey(snake.down,key = "Down")
screen.onkey(snake.left,key = "Left")
screen.onkey(snake.right,key = "Right")



#TODO 2: Move The Snake.
game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)

    snake.move_snake()

    #Detect Collision of Snake Face with Food.
    if snake.head.distance(food) < 15:
        food.refresh_food()
        scoreboard.increase_score()
        snake.extend()

    #Detect Collision with Wall.
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        scoreboard.reset()
        snake.reset()

    #Detect Collision with Tail.
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            scoreboard.reset()
            snake.reset()












screen.exitonclick()