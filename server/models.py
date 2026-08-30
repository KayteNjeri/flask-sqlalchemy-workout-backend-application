from datetime import date
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint, UniqueConstraint

#initialize ORM
db = SQLAlchemy()

# Define Models here
class Exercise(db.Model):
    __tablename__='exercises'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)

    workout_exercises = db.relationship("WorkoutExercises", back_populates="exercise", cascade="all, delete-orphan") #Exercise has many WorkoutExercises
    workouts = db.relationship("Workout", secondary="workout_exercises", viewonly=True) #Exercise has many Workouts through WorkoutExercises

    __table_args__ = (
        CheckConstraint("length(trim(name)) > 2", name="exercise_name_min_length"),
        CheckConstraint("length(trim(category)) > 2", name="exercise_category_min_length"),)

    @validates("name")
    def validate_name(self, key, name):
        if not isinstance(name, str):
            raise ValueError("Exercise name must be a string")

        name = name.strip()

        if len(name) < 2:
            raise ValueError("Exercise name must contain a minimum of 2 characters")

        return name

    @validates("category")
    def validate_category(self, key, category):
        if not isinstance(category, str):
            raise ValueError("Exercise category must be a string")

        category = category.strip()

        if len(category) < 2:
            raise ValueError("Exercise category must have a minimum of 2 characters")

        return category


class Workout(db.Model):
    __tablename__='workouts'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text, nullable=True)

    workout_exercises = db.relationship("WorkoutExercises", back_populates="workout", cascade="all, delete-orphan") #Workout has many WorkoutExercises
    exercises = db.relationship("Exercise", secondary="workout_exercises", viewonly=True) #Workout has many Exercises through WorkoutExercises

    __table_args__ = (
        CheckConstraint("duration_minutes > 0", name="minimum_workout_duration"),
        CheckConstraint("duration_minutes <= 1440", name="maximum_workout_duration"),)

    @validates("duration_minutes")
    def validate_duration_minutes(self, key, duration):
        if not isinstance(duration, int):
            raise ValueError("Duration must be an integer")

        if duration <= 0:
            raise ValueError("Duration must be greater than 0")

        if duration > 1440:
            raise ValueError("Duration cannot exceed 1440 minutes")

        return duration

    @validates("date")
    def validate_date(self, key, workout_date):
        if not isinstance(workout_date, date):
            raise ValueError("Date must be a valid date")

        return workout_date
    

class WorkoutExercises(db.Model):
    __tablename__='workout_exercises'

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    reps = db.Column(db.Integer, nullable=True)
    sets = db.Column(db.Integer, nullable=True)
    duration_seconds = db.Column(db.Integer, nullable=True)

    workout = db.relationship("Workout", back_populates="workout_exercises") #WorkoutExercise belongs to a Workout
    exercise = db.relationship("Exercise", back_populates="workout_exercises") #WorkoutExercise belongs to an Exercise

    __table_args__ = (
        UniqueConstraint("workout_id", "exercise_id", name="unique_workout_exercise"),
        CheckConstraint("reps IS NULL OR reps > 0", name="positive_reps"),
        CheckConstraint("sets IS NULL OR sets > 0", name="positive_sets"),
        CheckConstraint("duration_seconds IS NULL OR duration_seconds > 0", name="positive_duration_seconds"),)

    @validates("reps")
    def validate_reps(self, key, reps):
        if reps is not None:
            if not isinstance(reps, int) or reps <= 0:
                raise ValueError("Reps must be a positive integer.")

        return reps

    @validates("sets")
    def validate_sets(self, key, sets):
        if sets is not None:
            if not isinstance(sets, int) or sets <= 0:
                raise ValueError("Sets must be a positive integer.")

        return sets

    @validates("duration_seconds")
    def validate_duration_seconds(self, key, duration):
        if duration is not None:
            if not isinstance(duration, int) or duration <= 0:
                raise ValueError("Duration seconds must be a positive integer.")

        return duration


