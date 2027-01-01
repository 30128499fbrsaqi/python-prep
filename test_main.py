from main import calculate_weekly_study_hours


def test_calculate_weekly_study_hours() -> None:
    assert calculate_weekly_study_hours(3.5, 6) == 21.0
    assert calculate_weekly_study_hours(0.0, 5) == 0.0
