from turtle import Turtle, Screen
import time

# the beginning of time in computer and technology is the 1st of january 1970 00:00
# one reason one may want to learn to import everything at the top is for simplicity
my_screen = Screen()
my_screen.bgcolor('black')
# to label the screen
my_screen.title('My Snake Game')
my_screen.setup(width=600, height=600)
# tracer turns off and on the animation on the screen and 0 turns it off.
my_screen.tracer(0)

# position must start from zero to avoid having a visible line because turtle would move from 0,0 coordinates to there
# in creating class as in OOP, positions and segments get attributed
positions = [(0, 0), (-20, 0), (-40, 0)]
segments = []

# in creating class, this gets a function create_snake, which also gets attributed . Remember in OOP everything gets
# attributed
for position in positions:
    # turtle has different shapes, so for a small basic shape one can call it directly
    # After observation and test, I realised the main reason to use turtle shape is because, turtle does the movement
    # after drawing your shape, you need it to move on its own and only turtle moves, there may be a way , but
    # I couldn't figure it out
    # if there's a way to assign shapes to turtle then that solves the problem
    snake = Turtle('square')
    snake.color('white')
    snake.penup()
    snake.goto(position)
    segments.append(snake)
# where you update your screen matters
# without update, the animation i,e. object on the screen won't work.
# after tracer use update, in this case it merges the body and makes it look more like a real snake

Game_is = True
while Game_is:
    # updating the screen before the forloop, helps the snake move with separation
    my_screen.update()
    time.sleep(0.1)
    # for objects in segments:
    # objects.forward(40)
    # the for objects in segments is blanked out cos progressively, it won't be able to turn left or right as a group
    # since the objects are not linked
    # Here is a loop in reverse order. Read below to understand
    for object_number in range(len(segments) - 1, 0, -1):
        # range (start , stop, step)
        # start is where you want the range to start from, to stop and step is how many paces you want it to
        # skip to arrive at a number. For example, 123 and want it to be 321 solution would be: 3, 1,-1 = 3, 3-1, 2-1
        # we did the same above but because we are dealing with a list we had to work with the length of the list.
        new_x = segments[object_number - 1].xcor()
        # segments[object_number -1] because we want the 3 to move to 2, and 2 to move to 1 and 1 to move forward
        # therefore our snake moves forward.
        new_y = segments[object_number - 1].ycor()
        segments[object_number].goto(new_x, new_y)
    # we would be getting hole of the segment in the first position in order to move.
    segments[0].forward(20)
    segments[0].left(90)
    # times to know the next time the computer need to carry out the next execution. number means seconds eg 2   s

my_screen.exitonclick()
