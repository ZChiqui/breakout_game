"""Utility helpers for the Turtle Breakout game."""

from __future__ import annotations


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Clamp a floating-point value to the inclusive range [minimum, maximum]."""
    return max(min(value, maximum), minimum)
