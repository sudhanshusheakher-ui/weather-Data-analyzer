"""Data model for a single day's weather observation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Observation:
    """One day's temperature (degrees C) and rainfall (mm)."""

    day: str
    temperature: float
    rainfall: float

    def __post_init__(self):
        if not self.day or not self.day.strip():
            raise ValueError("Day label cannot be empty.")
        if self.rainfall < 0:
            raise ValueError("Rainfall cannot be negative.")
        if not -90 <= self.temperature <= 60:
            raise ValueError("Temperature must be between -90 and 60 degrees C.")
