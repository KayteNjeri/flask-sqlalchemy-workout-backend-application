#!/usr/bin/env python3

from datetime import date

from app import app
from models import db, Exercise, Workout, WorkoutExercise

with app.app_context():

	# reset data and add new example data, committing to db 
   print("Clearing existing data ...")

   WorkoutExercise.query.delete()
   Workout.query.delete()
   Exercise.query.delete()

   print("Creating exercises ...")

   running = Exercise(name="Running", category="Cardio", equipment_needed=False)
   squats = Exercise(name="Squats", category="Legs", equipment_needed=False)
   bench_press = Exercise(name="Bench Press", category="Chest", equipment_needed=True)
   push_up = Exercise(name="Push Up", category="Strength", equipment_needed=False)
   plank = Exercise(name="Plank", category="Abdominal Muscles", equipment_needed=True)

   db.session.add_all([running, squats, bench_press, push_up, plank])
   db.session.commit()

   print("Creating Workouts ...")

   workout1 = Workout(date=date(2026, 8, 15), duration_minutes=40, notes="Full body workout")
   workout2 = Workout(date=date(2026, 8, 16), duration_minutes=35, notes="Leg day")
   workout3 = Workout(date=date(2026, 8, 17), duration_minutes=60, notes="Upper body workout")

   db.session.add_all([workout1, workout2, workout3])
   db.session.commit()

   print("Creating workout exercises ...")

   workout_exercise1 = WorkoutExercise(workout_id=workout1.id, exercise_id=running.id, duration_seconds=2400)
   workout_exercise2 = WorkoutExercise(workout_id=workout2.id, exercise_id=squats.id, reps=15, sets=3)
   workout_exercise3 = WorkoutExercise(workout_id=workout3.id, exercise_id=bench_press.id, reps=12, sets=4)
   workout_exercise4 = WorkoutExercise(workout_id=workout1.id, exercise_id=push_up.id, reps=17, sets=5)
   workout_exercise5 = WorkoutExercise(workout_id=workout3.id, exercise_id=plank.id, reps=10, sets=4)

   db.session.add_all([workout_exercise1, workout_exercise2, workout_exercise3, workout_exercise4, workout_exercise5])
   db.session.commit()

   print("Data seeding successful!")


