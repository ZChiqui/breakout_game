"""Main BreakoutGame class orchestrating gameplay."""

from __future__ import annotations

import random
import time
import turtle

from ball import Ball
from brick import Brick
from config import (
    BALL_SIZE,
    BRICK_HEIGHT,
    BRICK_SPACING,
    FRAME_DELAY,
    INITIAL_LIVES,
    LEVELS,
    PADDLE_HEIGHT,
    PADDLE_WIDTH,
    PADDLE_Y,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    SIDE_MARGIN,
    TOP_MARGIN,
)
from paddle import Paddle


class BreakoutGame:
    """Full Breakout experience composed from individual game objects."""

    def __init__(self) -> None:
        self.screen = turtle.Screen()
        self.screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
        self.screen.title("Breakout - Turtle Edition")
        self.screen.bgcolor("black")
        self.screen.tracer(0)

        self.paddle = Paddle(boundary_x=SCREEN_WIDTH / 2 - SIDE_MARGIN)
        self.ball = Ball()
        self.bricks: list[Brick] = []

        self.hud = turtle.Turtle()
        self.hud.hideturtle()
        self.hud.penup()
        self.hud.color("white")

        self.message = turtle.Turtle()
        self.message.hideturtle()
        self.message.penup()
        self.message.color("white")

        self.score = 0
        self.lives = INITIAL_LIVES
        self.level_number = 0
        self.current_level: dict | None = None
        self.running = True

        self.screen.listen()
        self.screen.onkeypress(self._handle_left_press, "Left")
        self.screen.onkeyrelease(self._handle_left_release, "Left")
        self.screen.onkeypress(self._handle_right_press, "Right")
        self.screen.onkeyrelease(self._handle_right_release, "Right")
        self.screen.onkeypress(self.quit_game, "Escape")
        self.screen.onkeypress(self.quit_game, "q")

    def _handle_left_press(self) -> None:
        self.paddle.start_move(-1)

    def _handle_left_release(self) -> None:
        self.paddle.stop_move(-1)

    def _handle_right_press(self) -> None:
        self.paddle.start_move(1)

    def _handle_right_release(self) -> None:
        self.paddle.stop_move(1)

    def quit_game(self) -> None:
        self.running = False

    def update_hud(self) -> None:
        self.hud.clear()
        self.hud.goto(-SCREEN_WIDTH / 2 + 20, SCREEN_HEIGHT / 2 - 40)
        self.hud.write(
            f"Level: {self.level_number}   Score: {self.score}   Lives: {self.lives}",
            align="left",
            font=("Courier", 16, "normal"),
        )

    def clear_bricks(self) -> None:
        for brick in self.bricks:
            brick.hideturtle()
        self.bricks.clear()

    def build_level(self, level_config: dict) -> None:
        self.clear_bricks()
        self.current_level = level_config
        rows = level_config["rows"]
        cols = level_config["cols"]
        vertical_spacing = BRICK_HEIGHT + BRICK_SPACING
        available_width = SCREEN_WIDTH - SIDE_MARGIN * 2
        brick_width = (available_width - (cols - 1) * BRICK_SPACING) / cols
        top_start = SCREEN_HEIGHT / 2 - TOP_MARGIN
        for row_index, row in enumerate(rows):
            y = top_start - row_index * vertical_spacing
            for col in range(cols):
                x = (
                    -SCREEN_WIDTH / 2
                    + SIDE_MARGIN
                    + brick_width / 2
                    + col * (brick_width + BRICK_SPACING)
                )
                moving_cols = level_config.get("moving_cols_pattern")
                is_moving = row.get("moving", False)
                if is_moving and moving_cols is not None:
                    is_moving = col in moving_cols
                move_speed = level_config.get("moving_speed", 0.0) if is_moving else 0.0
                brick = Brick(
                    position=(x, y),
                    width=brick_width,
                    height=BRICK_HEIGHT,
                    hits=row["hits"],
                    color_sequence=row["color_sequence"],
                    score_value=row["score"],
                    is_moving=is_moving,
                    move_speed=move_speed,
                )
                self.bricks.append(brick)
        self.update_hud()

    def reset_ball_and_paddle(self, delay: float = 0.75) -> None:
        self.ball.reset((0, PADDLE_Y + PADDLE_HEIGHT / 2 + BALL_SIZE / 2))
        self.ball.launch(self.current_level["ball_speed"] if self.current_level else 5.25)
        self.ball.nudge_up()
        self.paddle.reset_position()
        self.update_hud()
        self.screen.update()
        time.sleep(delay)

    def run_level(self, level_config: dict) -> bool:
        self.reset_ball_and_paddle(delay=0.5)
        bricks_remaining = len(self.bricks)
        while self.running and self.lives > 0 and bricks_remaining > 0:
            time.sleep(FRAME_DELAY)
            self.paddle.update()
            self.ball.move()
            self.handle_wall_collisions()
            self.handle_paddle_collision(level_config)
            bricks_remaining -= self.handle_brick_collisions(level_config)
            for brick in self.bricks:
                brick.update_motion()
            self.screen.update()
        return bricks_remaining == 0 and self.lives > 0 and self.running

    def handle_wall_collisions(self) -> None:
        max_x = SCREEN_WIDTH / 2 - BALL_SIZE / 2
        max_y = SCREEN_HEIGHT / 2 - BALL_SIZE / 2
        if self.ball.xcor() <= -max_x:
            self.ball.setx(-max_x)
            self.ball.bounce_x()
        if self.ball.xcor() >= max_x:
            self.ball.setx(max_x)
            self.ball.bounce_x()
        if self.ball.ycor() >= max_y:
            self.ball.sety(max_y)
            self.ball.bounce_y()
        if self.ball.ycor() < -SCREEN_HEIGHT / 2 - 20:
            self.lives -= 1
            self.update_hud()
            if self.lives > 0:
                self.reset_ball_and_paddle()
            else:
                self.ball.reset((0, -SCREEN_HEIGHT / 2 + 40))

    def handle_paddle_collision(self, level_config: dict) -> None:
        if self.ball.dy < 0 and self.ball.ycor() <= PADDLE_Y + PADDLE_HEIGHT / 2 + BALL_SIZE / 2:
            if abs(self.ball.xcor() - self.paddle.xcor()) <= PADDLE_WIDTH / 2 + BALL_SIZE / 2:
                offset = (self.ball.xcor() - self.paddle.xcor()) / (PADDLE_WIDTH / 2)
                offset = max(min(offset, 1.0), -1.0)
                self.ball.sety(PADDLE_Y + PADDLE_HEIGHT / 2 + BALL_SIZE / 2)
                self.ball.dy = abs(self.ball.dy)
                new_dx = level_config["ball_speed"] * offset
                if -0.5 < new_dx < 0.5:
                    new_dx = 0.5 * (1 if new_dx >= 0 else -1)
                self.ball.dx = new_dx
                self.ball.ensure_speed(level_config["ball_speed"] * 1.6)

    def handle_brick_collisions(self, level_config: dict) -> int:
        destroyed = 0
        ball_left = self.ball.xcor() - BALL_SIZE / 2
        ball_right = self.ball.xcor() + BALL_SIZE / 2
        ball_top = self.ball.ycor() + BALL_SIZE / 2
        ball_bottom = self.ball.ycor() - BALL_SIZE / 2
        for brick in self.bricks:
            if not brick.active:
                continue
            brick_left = brick.xcor() - brick.width / 2
            brick_right = brick.xcor() + brick.width / 2
            brick_top = brick.ycor() + brick.height / 2
            brick_bottom = brick.ycor() - brick.height / 2
            if (
                ball_right >= brick_left
                and ball_left <= brick_right
                and ball_top >= brick_bottom
                and ball_bottom <= brick_top
            ):
                horizontal_penetration = min(ball_right - brick_left, brick_right - ball_left)
                vertical_penetration = min(ball_top - brick_bottom, brick_top - ball_bottom)
                if horizontal_penetration < vertical_penetration:
                    self.ball.bounce_x()
                else:
                    self.ball.bounce_y()
                if brick.hit():
                    destroyed += 1
                    self.score += brick.score_value
                self.update_hud()
                if level_config.get("random_spin"):
                    self.ball.dx += random.uniform(-0.4, 0.4)
                    self.ball.ensure_speed(level_config["ball_speed"] * 1.8)
                break
        return destroyed

    def show_message(self, text: str) -> None:
        self.message.clear()
        self.message.goto(0, 0)
        self.message.write(text, align="center", font=("Courier", 24, "bold"))

    def play(self) -> None:
        for index, level in enumerate(LEVELS, start=1):
            if not self.running or self.lives <= 0:
                break
            self.level_number = index
            self.build_level(level)
            cleared = self.run_level(level)
            if not cleared:
                break
            if index < len(LEVELS):
                self.show_message(f"{level['name']} cleared!")
                self.screen.update()
                time.sleep(1.2)
                self.message.clear()
        if self.lives <= 0 or not self.running:
            self.show_message(f"Game Over! Final Score: {self.score}")
        else:
            self.show_message(f"Victory! Final Score: {self.score}")
        self.screen.update()
        turtle.mainloop()
