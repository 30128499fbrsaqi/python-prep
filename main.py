def calculate_weekly_study_hours(daily_hours: float, days_per_week: int) -> float:
    return daily_hours * days_per_week


def main() -> None:
    name = "Saqib"
    target_role = "Cloud & DevOps Engineer"
    daily_hours = 3.5
    days_per_week = 6

    total_hours = calculate_weekly_study_hours(daily_hours, days_per_week)
    print(f"Developer: {name} | Goal: {target_role}")
    print(f"Weekly study commitment: {total_hours} hours")


if __name__ == "__main__":
    main()