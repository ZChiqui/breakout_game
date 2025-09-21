"""Brick implementation for the Turtle Breakout game."""

from __future__ import annotations

import turtle

from config import SCREEN_WIDTH, SIDE_MARGIN
from utils import clamp


class Brick(turtle.Turtle):
    """Breakable (and optionally moving) brick."""

    def __init__(
        self,
        position: tuple[float, float],
        width: float,
        height: float,
        hits: int,
        color_sequence: list[str],
        score_value: int,
        is_moving: bool = False,
        move_speed: float = 0.0,
        move_bounds: tuple[float, float] | None = None,
    ) -> None:
        super().__init__(shape="square")
        self.speed(0)
        self.penup()
        self.goto(position)
        self.hits_remaining = hits
        self.color_sequence = color_sequence
        self.score_value = score_value
        self.is_moving = is_moving
        self.move_speed = move_speed
        self.move_bounds = move_bounds or (-SCREEN_WIDTH // 2 + SIDE_MARGIN, SCREEN_WIDTH // 2 - SIDE_MARGIN)
        self.move_direction = 1
        self.width = width
        self.height = height
        self.active = True
        self.shapesize(stretch_wid=height / 20, stretch_len=width / 20)
        self.update_color()

    def hit(self) -> bool:
        if not self.active:
            return False
        self.hits_remaining -= 1
        if self.hits_remaining <= 0:
            self.active = False
            self.hideturtle()
            return True
        self.update_color()
        return False

    def update_color(self) -> None:
        index = clamp(len(self.color_sequence) - self.hits_remaining, 0, len(self.color_sequence) - 1)
        self.color(self.color_sequence[int(index)])

    def update_motion(self) -> None:
        if not self.is_moving or not self.active:
            return
        new_x = self.xcor() + self.move_speed * self.move_direction
        left_bound, right_bound = self.move_bounds
        if new_x - self.width / 2 <= left_bound or new_x + self.width / 2 >= right_bound:
            self.move_direction *= -1
            new_x = clamp(new_x, left_bound + self.width / 2, right_bound - self.width / 2)
        self.setx(new_x)
