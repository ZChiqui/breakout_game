# Turtle Breakout

## Overview
Turtle Breakout is a modern take on the arcade classic, built with Python''s built-in `turtle` module. Guide the paddle, keep the ball in play, and clear every brick across a sequence of handcrafted levels with escalating challenge.

## Features
- Multi-level campaign with unique layouts, brick durability, and increasing ball speed.
- Moving bricks, randomized ball spin, and color-coded hit points to keep each stage fresh.
- Heads-up display tracking score, lives, and progression.
- Smooth paddle controls that support held keys for responsive movement.

## Controls
- `Left` / `Right`: Move the paddle.
- `Q` or `Esc`: Quit the current run.

## Getting Started
1. Ensure you have Python 3.10+ installed (the standard library `turtle` module is required).
2. From this project directory, run the game:
   ```bash
   python breakout.py
   ```

The `turtle` graphics window will open in a separate window. Close it or press `Q`/`Esc` to exit.

## Project Structure
- `breakout.py`: Entry point that boots the game loop.
- `game.py`: Orchestrates the main loop, input handling, HUD, collision detection, and level progression.
- `paddle.py`, `ball.py`, `brick.py`: Game object classes with their own movement and collision logic.
- `config.py`: Central location for screen dimensions, paddle/ball tuning, and level definitions.
- `utils.py`: Shared helper utilities (e.g., value clamping).

## Configuration
Tweak gameplay quickly via `config.py`:
- Adjust presentation and feel under the general constants (screen size, paddle speed, ball size, etc.).
- Modify or add level dictionaries in `LEVELS` to experiment with layouts, brick toughness, and special behaviors such as moving columns or randomized spin.

Experiment with new level ideas, tune the physics, or extend the HUD to make the game your own. Have fun breaking bricks!
