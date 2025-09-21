"""Ball implementation for the Turtle Breakout game."""

from __future__ import annotations

import random
import turtle

from config import BALL_SIZE


class Ball(turtle.Turtle):
    """Bouncing ball that interacts with the paddle and bricks."""

    def __init__(self) -> None:
        super().__init__(shape="circle")
        self.speed(0)
        self.color("white")
        self.penup()
        self.shapesize(stretch_len=BALL_SIZE / 20, stretch_wid=BALL_SIZE / 20)
        self.dx = 0.0
        self.dy = 0.0
        self.base_speed = 5.25

    def launch(self, base_speed: float) -> None:
        self.base_speed = base_speed
        direction = random.choice([-1, 1])
        self.dx = direction * base_speed
        self.dy = base_speed

    def move(self) -> None:
        self.goto(self.xcor() + self.dx, self.ycor() + self.dy)

    def bounce_x(self) -> None:
        self.dx *= -1

    def bounce_y(self) -> None:
        self.dy *= -1

    def reset(self, position: tuple[float, float]) -> None:
        self.goto(position)
        self.dx = 0.0
        self.dy = 0.0

    def ensure_speed(self, maximum: float) -> None:
        speed = (self.dx ** 2 + self.dy ** 2) ** 0.5
        if speed == 0:
            self.launch(self.base_speed)
            return
        if speed > maximum:
            scale = maximum / speed
            self.dx *= scale
            self.dy *= scale

    def nudge_up(self) -> None:
        self.sety(self.ycor() + 2)
