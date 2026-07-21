from turtle import Turtle, Screen

# Initialize the turtle and screen components
tim = Turtle()
screen = Screen()


def move_forwards():
    """Moves the turtle forward by 10 paces."""
    tim.forward(10)


def move_backwards():
    """Moves the turtle backward by 10 paces."""
    tim.backward(10)


def turn_left():
    """Rotates the turtle counter-clockwise by 10 degrees."""
    new_heading = tim.heading() + 10
    tim.setheading(new_heading)


def turn_right():
    """Rotates the turtle clockwise by 10 degrees."""
    new_heading = tim.heading() - 10
    tim.setheading(new_heading)


def clear_screen():
    """Resets the drawing screen and puts turtle back at the center."""
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()


# Enable the screen to listen for keyboard inputs
screen.listen()

# Bind specific keys to the control functions
screen.onkey(key="w", fun=move_forwards)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a", fun=turn_left)
screen.onkey(key="d", fun=turn_right)
screen.onkey(key="c", fun=clear_screen)

# Keep the window open until it is manually closed
screen.exitonclick()
