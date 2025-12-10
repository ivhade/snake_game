from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        # i included int cos i have to convert it to an integer so i could use it and update the score
        # we then need to save it as the new attribute as self.high_score
        with open("../day 16/data.txt") as high_score:
            self.high_score = int(high_score.read())
        self.color('white')
        self.penup()
        self.hideturtle()
        self.goto(0, 270)
        # the f string ends after self.scores
        # you can make the font a constance
        self.update_scores()

    def update_scores(self):
        self.clear()
        self.write(f"Score: {self.score}  High Score: {self.high_score}", align='center', font=('Arial', 24, 'normal'))

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            # the relative file path here is for accessing another project from another project in the same project
            # data.txt is in day 16 project, all on pycharm
            with open("../day 16/data.txt", mode="w") as high_score:
                high_score.write(f"{self.high_score}")
        self.score = 0
        self.update_scores()

    """one of the changes she made as to reset the game that it clears the snake and reintroduce the snake by copying 
    the attributes to a method called reset, however this didn't get rid of the previous snake son the screen so she 
    sent them to a place outside the screen. for snake in segments goto (1000,1000") of course our screen i way smaller 
    that that"""

    # this function end_game performs the function as the file end-game.
    def end_game(self):
        self.goto(0, 0)
        self.write(arg='Game Over', align='center', font=('Courier', 24, 'bold'))

    def scores(self):
        # there was no point calling if head is greater than food because the main page already has
        # all of those instructions. Learn to think simply.
        # clearing the previous score with self.clear () but moved to the top  in update_scores method
        self.score += 1
        self.update_scores()
        # i think we wrote this twice cos everything must be attributed before we use them in a function
        # we didn't write arg, i.e, the argument because we had something (score) to replace it
        # the f string covers only the aspect where it is needed


