"""Text formatting for observations and analysis results."""

from typing import List

from . import analysis
from .models import Observation


def format_table(observations: List[Observation]) -> str:
    lines = [
        f"{'#':<3} {'Day':<14} {'Temp (C)':>9} {'Rain (mm)':>10}",
        "-" * 40,
    ]
    for i, o in enumerate(observations, 1):
        lines.append(f"{i:<3} {o.day:<14} {o.temperature:>9.1f} {o.rainfall:>10.1f}")
    return "\n".join(lines)


def format_classification(observations: List[Observation]) -> str:
    lines = [
        f"Ranges: Cold < {analysis.COLD_BELOW:g} C | "
        f"Moderate {analysis.COLD_BELOW:g}-{analysis.HOT_ABOVE:g} C | "
        f"Hot > {analysis.HOT_ABOVE:g} C",
        f"{'Day':<14} {'Temp (C)':>9}  Class",
        "-" * 36,
    ]
    for o, label in analysis.classify_days(observations):
        lines.append(f"{o.day:<14} {o.temperature:>9.1f}  {label}")
    return "\n".join(lines)


def format_comparison(observations: List[Observation]) -> str:
    lines = [
        f"{'Day':<14} {'Temp (C)':>9} {'vs Avg':>8} {'vs Prev':>8} {'Rank':>5}",
        "-" * 49,
    ]
    for row in analysis.compare_temperatures(observations):
        o = row["observation"]
        change = "-" if row["change"] is None else f"{row['change']:+.1f}"
        lines.append(
            f"{o.day:<14} {o.temperature:>9.1f} {row['diff_from_avg']:>+8.1f} "
            f"{change:>8} {row['rank']:>5}"
        )
    lines.append("(Rank 1 = warmest day)")
    return "\n".join(lines)


def format_summary(observations: List[Observation], rain_threshold: float) -> str:
    s = analysis.summary(observations, rain_threshold)
    hi, lo, wet = s["highest_temp"], s["lowest_temp"], s["wettest"]
    return "\n".join(
        [
            "=" * 40,
            "      WEATHER OBSERVATION SUMMARY",
            "=" * 40,
            f"Days observed          : {s['days']}",
            f"Average temperature    : {s['avg_temp']:.1f} C",
            f"Highest temperature    : {hi.temperature:.1f} C ({hi.day})",
            f"Lowest temperature     : {lo.temperature:.1f} C ({lo.day})",
            f"Wettest day            : {wet.day} ({wet.rainfall:.1f} mm)",
            f"Total rainfall         : {s['total_rain']:.1f} mm",
            f"Average rainfall       : {s['avg_rain']:.1f} mm/day",
            f"{'Days rain > ' + format(s['rain_threshold'], 'g') + ' mm':<23}: {s['days_above_threshold']}",
            f"Hot / Moderate / Cold  : {s['hot']} / {s['moderate']} / {s['cold']}",
            "=" * 40,
        ]
    )
