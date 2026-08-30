import pytest

from models import Exercise, Workout, WorkoutExercise


def test_exercise_name_must_be_string():
    with pytest.raises(ValueError):
        Exercise(
            name=123,
            category="Cardio",
            equipment_needed=False
        )


def test_exercise_category_must_be_string():
    with pytest.raises(ValueError):
        Exercise(
            name="Running",
            category=123,
            equipment_needed=False
        )


def test_workout_duration_must_be_positive():
    with pytest.raises(ValueError):
        Workout(
            date="2026-08-30",
            duration_minutes=0,
            notes="Invalid workout"
        )


def test_reps_must_be_positive():
    with pytest.raises(ValueError):
        WorkoutExercise(
            workout_id=1,
            exercise_id=1,
            reps=0,
            sets=3
        )


def test_sets_must_be_positive():
    with pytest.raises(ValueError):
        WorkoutExercise(
            workout_id=1,
            exercise_id=1,
            reps=10,
            sets=0
        )