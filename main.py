import turtle
from turtle import Screen
from rough import Snake
from food import Food
from scoreboard import Scoreboard
from endgame import Endgame

import time

my_screen = Screen()
my_screen.bgcolor('black')
my_screen.title('My Snake Game')
my_screen.setup(width=600, height=600)
my_screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()
endgame = Endgame()


my_screen.listen()
# binding keys to up, down, left and right keys on the keyboard of a computer are case-sensitive
my_screen.onkey(snake.up, 'Up')
my_screen.onkey(snake.down, 'Down')
my_screen.onkey(snake.left, 'Left')
my_screen.onkey(snake.right, 'Right')

Game_is = True
while Game_is:
    my_screen.update()
    time.sleep(0.1)
    snake.move()

    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.scores()

        # the above is the turtle distance module, which tells the distance between two things
        # here it is the distance between the snake and the food, hence the food is in brackets

    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        Game_is = False
        scoreboard.reset()
        endgame.end_game()



        # SLICING

    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            Game_is = False
            scoreboard.reset()
            endgame.end_game()



        # the code below works just fine .
'''
    for segment in snake.segments:
        if segment == snake.head:
            pass
        elif snake.head.distance(segment) < 10:
            Game_is = False
            endgame.end_game()
'''
my_screen.exitonclick()
