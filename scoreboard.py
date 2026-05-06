from turtle import Turtle
ALIGNMENT = "center"
FONT = "arial", 20, "normal"

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        with open("score.txt", "r") as file:
            self.high_score = int(file.read())
        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(-20, 260)
        self.update_scoreboard()


    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} Hight score: {self.high_score}", move=False, align=ALIGNMENT, font= FONT)

    def reset_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("score.txt", mode = "w") as file:
                file.write(f"{self.high_score}")
        self.score = 0
        self.update_scoreboard()

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()


    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write("Game Over", move=False, align=ALIGNMENT, font=FONT)

