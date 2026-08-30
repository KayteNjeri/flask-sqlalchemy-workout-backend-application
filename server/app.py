from flask import Flask, make_response
from flask_migrate import Migrate

from models import *

#instantiate a flask app
app = Flask(__name__)

#configure the app
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#Initialize migrations
migrate = Migrate(app, db)

db.init_app(app)

# Define Routes here
#Workouts Endpoints
#GET /workouts -->List all workouts
@app.route("workouts", methods=["GET"])
def get_workouts():
    pass

#GET /workouts/<id> -->Show a single workout based on id, with its associated exercises
@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    pass

#POST /workouts --> Create a workout
@app.route("workouts", methods=["POST"])
def create_workout():
    pass

#DELETE /workouts/<id> ---> delete a workout
@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    pass

#Exercise endpoints
#GET /exercises --> list all exercises
@app.route("/exercises", methods=["GET"])
def get_exercises():
    pass

#GET /exercises/<id> --> Show an exercise and associated workouts
@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    pass

#POST /exercises --> Create an exercise
@app.route("/exercises", methods=["POST"])
def create_exercise():
    pass

#DELETE /exercises/<id> --> Delete an exercise
@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    pass

#Workout Exercise endpoint
#POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises--> Add an exercise to a workout
@app.route("/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises", methods=["POST"])
def add_exercise_to_workout(workout_id, exercise_id):
    pass








if __name__ == '__main__':
    app.run(port=5555, debug=True)
