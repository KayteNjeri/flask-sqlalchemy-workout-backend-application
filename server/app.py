from flask import Flask, jsonify, request
from flask_migrate import Migrate
from marshmallow import ValidationError

from models import db, Workout, Exercise, WorkoutExercise
from schemas import (WorkoutSchema, ExerciseSchema, WorkoutExerciseSchema)

#instantiate a flask app
app = Flask(__name__)

#configure the app
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#Initialize migrations
migrate = Migrate(app, db)

db.init_app(app)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()


@app.route("/")
def home():
    return {
        "message": "Workout API is running"
    }

# Define Routes here
#Workouts Endpoints
#GET /workouts -->List all workouts
@app.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()

    return jsonify(workouts_schema.dump(workouts)), 200

#GET /workouts/<id> -->Show a single workout based on id, with its associated exercises
@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = db.session.get(Workout, id)

    if not workout:
        return {"error": "Workout not found"}, 404

    return jsonify(workout_schema.dump(workout)), 200


#POST /workouts --> Create a workout
@app.route("/workouts", methods=["POST"])
def create_workout():
    try:
        data = workout_schema.load(request.get_json())

        workout = Workout(
            date=data["date"],
            duration_minutes=data["duration_minutes"],
            notes=data.get("notes")
        )

        db.session.add(workout)
        db.session.commit()

        return jsonify(workout_schema.dump(workout)), 201


    except ValidationError as error:
        return {"errors": error.messages}, 400

    except ValueError as error:
        db.session.rollback()

        return {"error": str(error)}, 400

#DELETE /workouts/<id> ---> delete a workout
@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = db.session.get(Workout, id)

    if not workout:
        return {"error": "Workout not found"}, 404

    db.session.delete(workout)
    db.session.commit()

    return {"message": "Workout deleted successfully"}, 200

#Exercise endpoints
#GET /exercises --> list all exercises
@app.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()

    return jsonify(exercises_schema.dump(exercises)), 200

#GET /exercises/<id> --> Show an exercise and associated workouts
@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = db.session.get(Exercise, id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    return jsonify(exercise_schema.dump(exercise)), 200

#POST /exercises --> Create an exercise
@app.route("/exercises", methods=["POST"])
def create_exercise():
    try:
        data = exercise_schema.load(request.get_json())

        exercise = Exercise(
            name=data["name"],
            category=data["category"],
            equipment_needed=data["equipment_needed"]
        )

        db.session.add(exercise)
        db.session.commit()

        return jsonify(exercise_schema.dump(exercise)), 201
    
    except ValidationError as error:
        return {"errors": error.messages}, 400

    except ValueError as error:
        db.session.rollback()

        return {"error": str(error)}, 400

#DELETE /exercises/<id> --> Delete an exercise
@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    db.session.delete(exercise)
    db.session.commit()

    return {"message": "Exercise deleted successfully"}, 200

#Workout Exercise endpoint
#POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises--> Add an exercise to a workout
@app.route("/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises", methods=["POST"])
def add_exercise_to_workout(workout_id, exercise_id):
    workout = db.session.get(Workout, workout_id)
    exercise = db.session.get(Exercise, exercise_id)

    if not workout:
        return {"error": "Workout not found"}, 404

    if not exercise:
        return {"error": "Exercise not found"}, 404

    existing = WorkoutExercise.query.filter_by(
        workout_id=workout_id,
        exercise_id=exercise_id
    ).first()

    if existing:
        return {"error": "The Exercise is already part of this workout."}, 409

    try:
        data = request.get_json() or {}

        data["workout_id"] = workout_id
        data["exercise_id"] = exercise_id

        data = workout_exercise_schema.load(data)

        workout_exercise = WorkoutExercise(
            workout_id=data["workout_id"],
            exercise_id=data["exercise_id"],
            reps=data.get("reps"),
            sets=data.get("sets"),
            duration_seconds=data.get("duration_seconds"))

        db.session.add(workout_exercise)
        db.session.commit()

        return jsonify(workout_exercise_schema.dump(workout_exercise)), 201

    except ValidationError as error:
        return {"errors": error.messages}, 400

    except ValueError as error:
        db.session.rollback()

        return {"error": str(error)}, 400



if __name__ == '__main__':
    app.run(port=5555, debug=True)
