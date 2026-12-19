"""Interactive menu for entering and analyzing weather observations."""

from . import analysis, report
from .models import Observation

MENU = """
===== Weather Observation Analyzer =====
 1. Enter observations
 2. Display all observations
 3. Average temperature
 4. Highest and lowest temperatures
 5. Day with highest rainfall
 6. Total and average rainfall
 7. Days with rainfall above a threshold
 8. Classify days (hot / moderate / cold)
 9. Compare temperatures across days
10. Summary of observations
 0. Exit
"""


def _read_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("  Please enter a valid number.")


def _read_int(prompt: str, minimum: int = 1) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if value >= minimum:
                return value
            print(f"  Please enter a number >= {minimum}.")
        except ValueError:
            print("  Please enter a whole number.")


def enter_observations(observations: list) -> None:
    count = _read_int("How many days do you want to enter? ")
    start = len(observations)
    for i in range(count):
        label = input(f"Day {start + i + 1} label [Day {start + i + 1}]: ").strip()
        label = label or f"Day {start + i + 1}"
        while True:
            temp = _read_float("  Temperature (C): ")
            rain = _read_float("  Rainfall (mm): ")
            try:
                observations.append(Observation(label, temp, rain))
                break
            except ValueError as err:
                print(f"  Invalid entry: {err}")
    print(f"Recorded {count} observation(s). Total: {len(observations)}.")


def run() -> None:
    observations: list = []
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            return
        if choice == "1":
            enter_observations(observations)
            continue
        if choice not in {str(n) for n in range(2, 11)}:
            print("Invalid option.")
            continue
        if not observations:
            print("No observations yet - choose option 1 first.")
            continue

        print()
        if choice == "2":
            print(report.format_table(observations))
        elif choice == "3":
            print(f"Average temperature: {analysis.average_temperature(observations):.1f} C")
        elif choice == "4":
            hi = analysis.highest_temperature(observations)
            lo = analysis.lowest_temperature(observations)
            print(f"Highest: {hi.temperature:.1f} C on {hi.day}")
            print(f"Lowest : {lo.temperature:.1f} C on {lo.day}")
        elif choice == "5":
            w = analysis.highest_rainfall(observations)
            print(f"Highest rainfall: {w.rainfall:.1f} mm on {w.day}")
        elif choice == "6":
            print(f"Total rainfall  : {analysis.total_rainfall(observations):.1f} mm")
            print(f"Average rainfall: {analysis.average_rainfall(observations):.1f} mm/day")
        elif choice == "7":
            threshold = _read_float("Rainfall threshold (mm): ")
            n = analysis.days_above_rainfall(observations, threshold)
            print(f"{n} day(s) with rainfall above {threshold:g} mm.")
        elif choice == "8":
            print(report.format_classification(observations))
        elif choice == "9":
            print(report.format_comparison(observations))
        elif choice == "10":
            threshold = _read_float("Rainfall threshold for summary (mm): ")
            print(report.format_summary(observations, threshold))
