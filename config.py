"""Configuration constants and level definitions for the Turtle Breakout game."""

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PADDLE_WIDTH = 100
PADDLE_HEIGHT = 20
PADDLE_Y = -SCREEN_HEIGHT // 2 + 60
PADDLE_MOVE_SPEED = 10
BALL_SIZE = 20
BRICK_HEIGHT = 25
BRICK_SPACING = 6
TOP_MARGIN = 60
SIDE_MARGIN = 60
FRAME_DELAY = 0.01
INITIAL_LIVES = 3

LEVELS = [
    {
        "name": "Level 1",
        "cols": 8,
        "ball_speed": 3.0,
        "random_spin": False,
        "rows": [
            {"hits": 1, "color_sequence": ["#e74c3c"], "score": 10, "moving": False},
            {"hits": 1, "color_sequence": ["#e74c3c"], "score": 10, "moving": False},
            {"hits": 1, "color_sequence": ["#e74c3c"], "score": 10, "moving": False},
        ],
    },
    {
        "name": "Level 2",
        "cols": 10,
        "ball_speed": 4.5,
        "random_spin": False,
        "rows": [
            {"hits": 1, "color_sequence": ["#3498db"], "score": 10, "moving": False},
            {"hits": 1, "color_sequence": ["#2ecc71"], "score": 10, "moving": False},
            {"hits": 1, "color_sequence": ["#9b59b6"], "score": 10, "moving": False},
            {"hits": 2, "color_sequence": ["#f1c40f", "#f9e79f"], "score": 20, "moving": False},
        ],
    },
    {
        "name": "Level 3",
        "cols": 12,
        "ball_speed": 6.0,
        "random_spin": True,
        "moving_speed": 1.0,
        "moving_cols_pattern": [0, 2, 4, 6, 8, 10],
        "rows": [
            {"hits": 3, "color_sequence": ["#9b59b6", "#bb8fce", "#d7bde2"], "score": 30, "moving": False},
            {"hits": 2, "color_sequence": ["#2980b9", "#5dade2"], "score": 20, "moving": True},
            {"hits": 2, "color_sequence": ["#27ae60", "#52be80"], "score": 20, "moving": False},
            {"hits": 1, "color_sequence": ["#e67e22"], "score": 10, "moving": True},
            {"hits": 1, "color_sequence": ["#c0392b"], "score": 10, "moving": False},
        ],
    },
]
