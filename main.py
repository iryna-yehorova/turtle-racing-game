from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width=500, height=400)
screen.bgcolor("white")
screen.title("Turtle Racing Game")

user_bet = screen.textinput(title='Make your bet', prompt='Which turtle will win the race? Enter a color: ')
is_race_on = False
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
all_turtles = []
y = 100

for color in colors:
    new_turtle = Turtle("turtle")
    new_turtle.color(color)
    new_turtle.penup()
    new_turtle.goto(x=-220, y=y)
    y -= 35
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        turtle.forward(random.randint(0, 15))

        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You won! The {user_bet} turtle is the winner!")
            else:
                print(f"You lost! The {winning_color} turtle is the winner!")
            break

screen.exitonclick()