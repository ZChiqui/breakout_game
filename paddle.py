"""Paddle implementation for the Turtle Breakout game."""

from __future__ import annotations

import turtle

from config import PADDLE_HEIGHT, PADDLE_WIDTH, PADDLE_Y, PADDLE_MOVE_SPEED
from utils import clamp


class Paddle(turtle.Turtle):
    """Player-controlled paddle with smooth horizontal motion."""

    def __init__(self, boundary_x: float) -> None:
        super().__init__(shape="square")
        self.speed(0)
        self.color("white")
        self.penup()
        self.shapesize(stretch_wid=PADDLE_HEIGHT / 20, stretch_len=PADDLE_WIDTH / 20)
        self.boundary_x = boundary_x
        self.move_speed = PADDLE_MOVE_SPEED
        self._active_directions: list[int] = []
        self.reset_position()

    def reset_position(self) -> None:
        self.goto(0, PADDLE_Y)
        self._active_directions.clear()

    def start_move(self, direction: int) -> None:
        if direction not in (-1, 1):
            return
        if direction in self._active_directions:
            return
        self._active_directions.append(direction)

    def stop_move(self, direction: int) -> None:
        if direction in self._active_directions:
            self._active_directions.remove(direction)

    def update(self) -> None:
        direction = self._active_directions[-1] if self._active_directions else 0
        if direction == 0:
            return
        new_x = clamp(self.xcor() + direction * self.move_speed, -self.boundary_x, self.boundary_x)
        self.setx(new_x)
