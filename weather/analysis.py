"""Analysis functions for a list of weather observations."""

from typing import List, Tuple

from .models import Observation

# Predefined classification ranges (degrees C).
COLD_BELOW = 15.0   # temperature <  15      -> Cold
HOT_ABOVE = 30.0    # temperature >  30      -> Hot
                    # 15 <= temperature <= 30 -> Moderate


def _require(observations: List[Observation]) -> None:
    if not observations:
        raise ValueError("No observations entered yet.")


def average_temperature(observations: List[Observation]) -> float:
    _require(observations)
    return sum(o.temperature for o in observations) / len(observations)


def highest_temperature(observations: List[Observation]) -> Observation:
    _require(observations)
    return max(observations, key=lambda o: o.temperature)


def lowest_temperature(observations: List[Observation]) -> Observation:
    _require(observations)
    return min(observations, key=lambda o: o.temperature)


def highest_rainfall(observations: List[Observation]) -> Observation:
    _require(observations)
    return max(observations, key=lambda o: o.rainfall)


def total_rainfall(observations: List[Observation]) -> float:
    _require(observations)
    return sum(o.rainfall for o in observations)


def average_rainfall(observations: List[Observation]) -> float:
    return total_rainfall(observations) / len(observations)


def days_above_rainfall(observations: List[Observation], threshold: float) -> int:
    """Count days whose rainfall is strictly above the threshold."""
    _require(observations)
    return sum(1 for o in observations if o.rainfall > threshold)


def classify_temperature(temperature: float) -> str:
    if temperature > HOT_ABOVE:
        return "Hot"
    if temperature < COLD_BELOW:
        return "Cold"
    return "Moderate"


def classify_days(observations: List[Observation]) -> List[Tuple[Observation, str]]:
    _require(observations)
    return [(o, classify_temperature(o.temperature)) for o in observations]


def compare_temperatures(observations: List[Observation]):
    """Compare temperatures across days.

    Returns a list of dicts with, for each day:
      - diff_from_avg: temperature minus the overall average
      - change: change from the previous day (None for the first day)
      - rank: 1 = warmest day
    """
    _require(observations)
    avg = average_temperature(observations)
    ranked = sorted(observations, key=lambda o: o.temperature, reverse=True)
    rank_of = {id(o): i + 1 for i, o in enumerate(ranked)}

    rows = []
    previous = None
    for o in observations:
        rows.append(
            {
                "observation": o,
                "diff_from_avg": o.temperature - avg,
                "change": None if previous is None else o.temperature - previous.temperature,
                "rank": rank_of[id(o)],
            }
        )
        previous = o
    return rows


def summary(observations: List[Observation], rain_threshold: float) -> dict:
    """Collect every statistic into one dict (used by the summary report)."""
    _require(observations)
    classes = [classify_temperature(o.temperature) for o in observations]
    return {
        "days": len(observations),
        "avg_temp": average_temperature(observations),
        "highest_temp": highest_temperature(observations),
        "lowest_temp": lowest_temperature(observations),
        "wettest": highest_rainfall(observations),
        "total_rain": total_rainfall(observations),
        "avg_rain": average_rainfall(observations),
        "rain_threshold": rain_threshold,
        "days_above_threshold": days_above_rainfall(observations, rain_threshold),
        "hot": classes.count("Hot"),
        "moderate": classes.count("Moderate"),
        "cold": classes.count("Cold"),
    }
