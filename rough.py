from turtle import Turtle

POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVEMENT = 20
LEFT = 180
RIGHT = 0
UP = 90
DOWN = 270


class Snake:

    def __init__(self):
        self.segments = []
        # creating self in this case requires a method. So since we cannot just attach the formula directly
        # because in OOP we need an attribute and a method and attributes do not carry functions
        # it is also self.create_snake() , function because it is a method.
        self.create_snake()
        # here's the head of the snake created after snake was created below
        self.head = self.segments[0]

    def create_snake(self):
        for position in POSITIONS:
            snake = Turtle('square')
            snake.color('white')
            snake.penup()
            snake.goto(position)
            # appending the snake to a list above self.segments
            self.segments.append(snake)

    # we want to increase the snake everytime it eats the food
    # position in def add_segment is referring to the def create_snake for loop above
    # we could also remove the entire code above in def create-snake and after for replace self.add_segment after for
    # positions in POSITIONS, would work the same
    # apparently this function is the extension, the reason we need the function separately is so we could use
    # it as an extension
    def add_segment(self, position):
        snake = Turtle('square')
        snake.color('white')
        snake.penup()
        snake.goto(position)
        self.segments.append(snake)

    # this function is how it extends
    # remember that the end of a list in python is -1, therefore a list could count in reverse from -1

    def extend(self):
        # literally appending it to segments
        # position is a turtle module
        # here we are getting hold of where we want to add the segment and -1 is the end of self.segments
        # basically this formula just means we are adding a segment to the end of the list while .position()
        # is a function in turtle which shows wherever the position of the turtle is at that point since it returns
        # turtle's current location
        self.add_segment(self.segments[-1].position())

    def move(self):
        # this is range in 3 values, where the 3rd value is the number of values it's supposed to skip. the first
        # is the first value, second is the last and 3rd is the skip value, so if you want it to pick every 2 numbers,
        # 2 becomes the 3rd value
        for object_number in range(len(self.segments) - 1, 0, -1):
            # we are subtracting object_number - 1 because we want the object in the list to take space of the other eg
            # 3 takes 2, 2 takes 1 and 1 moves forward
            new_x = self.segments[object_number - 1].xcor()
            new_y = self.segments[object_number - 1].ycor()
            self.segments[object_number].goto(new_x, new_y)
        self.head.forward(MOVEMENT)

    #  turtle setheading is better
    def up(self):
        if self.head.heading()!= DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

# import time

# print(time.asctime())
# to find the time of the day, this provides minutes, second, date and day


# To Register Shapes on Turtle... use the register shape module which requires the shape name and coordinates to
# to customise shapes.
