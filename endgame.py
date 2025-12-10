from turtle import Turtle


class Endgame(Turtle):

    def __init__(self):
        super().__init__()
        self.color('white')
        self.penup()
        self.hideturtle()
        # the f string ends after self.scores
        # you can make the font a constance
        self.write(arg= 'Game Over', align='center', font=('Courier', 24, 'bold'))
        self.clear()

    def end_game(self):
        self.write(arg='Game Over', align='center', font=('Courier', 24, 'bold'))
