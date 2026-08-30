# 🏋️ Flask SQLAlchemy Workout Management API

## 📌 Project Description

The **Workout Management Backend API** is a backend application built with **Python, Flask, SQLAlchemy, Marshmallow, and SQLite**.

The API is designed for a workout tracking application used by personal trainers. It allows trainers to create and manage workouts, maintain reusable exercises, and associate exercises with specific workouts while recording details such as sets, repetitions, and duration.

The application supports:

* Creating workouts
* Viewing all workouts
* Viewing a single workout with its associated exercises
* Deleting workouts
* Creating exercises
* Viewing all exercises
* Viewing a single exercise with its associated workouts
* Deleting exercises
* Adding exercises to workouts
* Validating data using Marshmallow and SQLAlchemy validators
* Preventing duplicate exercises from being added to the same workout

The project uses a many-to-many relationship between **Workout** and **Exercise**, managed through the **WorkoutExercise** association model.

---

## 🛠️ Technologies Used

* Python 3.12
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Marshmallow
* SQLite
* Pytest
* Pipenv
* Git and GitHub

---

## 📁 Project Structure

```text
flask-sqlalchemy-workout-backend-application/
│
├── .pytest_cache/
│
├── server/
│   ├── instance/
│   │   └── app.db
│   │
│   ├── app.py
│   ├── models.py
│   ├── schemas.py
│   ├── seed.py
│   │
│   └── migrations/
│       ├── versions/
│       ├── alembic.ini
│       ├── env.py
│       └── script.py.mako
│
├── tests/
│   ├── __init__.py
│   └── test_models.py
│
├── .gitignore
├── Pipfile
├── Pipfile.lock
└── README.md
```

---

## 🏗️ Application Architecture

The application follows a structured backend architecture:

* `app.py` – Creates and configures the Flask application and defines API routes.
* `models.py` – Defines SQLAlchemy database models, relationships, validations, and constraints.
* `schemas.py` – Defines Marshmallow schemas for serialization and request validation.
* `seed.py` – Populates the database with sample data.
* `migrations/` – Contains database migration files managed by Flask-Migrate.
* `tests/` – Contains Pytest tests for model validations.

---

# 🗄️ Database

The application uses **SQLite** as its relational database.

The SQLite database file is located at:

```text
server/instance/app.db
```

The database is managed using:

* **Flask-SQLAlchemy** for database operations
* **Flask-Migrate** for database migrations

The database contains three main tables:

* `exercises`
* `workouts`
* `workout_exercises`

---

# 🔗 Database Relationships

The application has a many-to-many relationship between `Workout` and `Exercise`.

```text
Workout
   │
   │ One-to-Many
   ▼
WorkoutExercise
   ▲
   │ Many-to-One
   │
Exercise
```

A workout can contain multiple exercises, and an exercise can belong to multiple workouts.

The `WorkoutExercise` model stores additional information about an exercise in a workout, including:

* Repetitions (`reps`)
* Sets (`sets`)
* Duration in seconds (`duration_seconds`)

---

# ⚙️ Installation Instructions

## 1. Clone the Repository

```bash
git clone https://github.com/KayteNjeri/flask-sqlalchemy-workout-backend-application
```

Navigate into the project directory:

```bash
cd flask-sqlalchemy-workout-backend-application
```

---

## 2. Install Dependencies

This project uses **Pipenv** for dependency management.

Install the project dependencies:

```bash
pipenv install
```

Activate the virtual environment:

```bash
pipenv shell
```

---

# 🗄️ Database Migration

Navigate into the `server` directory:

```bash
cd server
```

The project already contains a `migrations` folder.

Run the migrations:

```bash
flask db upgrade
```

This creates and updates the database tables.

> **Note:** Do not run `flask db init` since the `migrations` folder already exists.

When you make changes to your models in the future, create a new migration using:

```bash
flask db migrate -m "Describe database changes"
```

Then apply the migration:

```bash
flask db upgrade
```

---

# 🌱 Seeding the Database

After setting up the database, populate it with sample data.

From the `server` directory, run:

```bash
python seed.py
```

The seed file creates sample:

### Exercises

* Running
* Squats
* Bench Press
* Push Up
* Plank

### Workouts

* Full body workout
* Leg day
* Upper body workout

The seed file also creates relationships between workouts and exercises.

Successful output should look similar to:

```bash
Clearing existing data ...
Creating exercises ...
Creating Workouts ...
Creating workout exercises ...
Data seeding successful!
```

---

# ▶️ Running the Application

From the `server` directory, run:

```bash
python app.py
```

The API will run on:

```text
http://127.0.0.1:5555
```

You can test the home endpoint by visiting:

```text
http://127.0.0.1:5555/
```

Expected response:

```json
{
  "message": "Workout API is running"
}
```

---

# 📡 API Endpoints

# 🏋️ Workouts

## Get All Workouts

**GET**

```text
/workouts
```

Returns a list of all workouts.

---

## Get a Single Workout

**GET**

```text
/workouts/<id>
```

Returns a specific workout using its ID, including its associated exercises.

### Example

```text
/workouts/2
```

### Response

```json
{
    "date": "2026-08-16",
    "duration_minutes": 35,
    "id": 2,
    "notes": "Leg day",
    "workout_exercises": [
        {
            "duration_seconds": null,
            "exercise": {
                "category": "Legs",
                "equipment_needed": false,
                "id": 2,
                "name": "Squats"
            },
            "exercise_id": 2,
            "id": 2,
            "reps": 15,
            "sets": 3,
            "workout_id": 2
        }
    ]
}
```

---

## Create a Workout

**POST**

```text
/workouts
```

### Example Request Body

```json
{
  "date": "2026-08-30",
  "duration_minutes": 45,
  "notes": "Morning workout"
}
```

### Validation Rules

* Date must be valid.
* Duration must be greater than 0.
* Duration cannot exceed 1440 minutes.

---

## Delete a Workout

**DELETE**

```text
/workouts/<id>
```

### Example

```text
/workouts/1
```

### Success Response

```json
{
  "message": "Workout deleted successfully"
}
```

---

# 🏃 Exercises

## Get All Exercises

**GET**

```text
/exercises
```

Returns all exercises.

---

## Get a Single Exercise

**GET**

```text
/exercises/<id>
```

Returns a specific exercise and its associated workouts.

### Example

```text
/exercises/1
```

---

## Create a New Exercise

**POST**

```text
/exercises
```

### Example Request Body

```json
{
  "name": "Cycling",
  "category": "Cardio",
  "equipment_needed": false
}
```

### Validation Rules

* Exercise name must be a string.
* Exercise name must contain at least 3 characters.
* Category must be a string.
* Category must contain at least 3 characters.
* `equipment_needed` must be a boolean.

---

## Delete an Exercise

**DELETE**

```text
/exercises/<id>
```

### Example

```text
/exercises/1
```

### Success Response

```json
{
  "message": "Exercise deleted successfully"
}
```

---

# 🔗 Workout Exercises

## Add an Exercise to a Workout

**POST**

```text
/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises
```

This endpoint adds an existing exercise to an existing workout.

### Example

```text
/workouts/1/exercises/2/workout_exercises
```

### Example Request Body for Repetitions and Sets

```json
{
  "reps": 15,
  "sets": 3
}
```

### Example Request Body for Duration-Based Exercise

```json
{
  "duration_seconds": 1800
}
```

### Validation

At least one of the following exercise measurements must be provided:

* `reps`
* `sets`
* `duration_seconds`

The API prevents the same exercise from being added multiple times to the same workout.

If a duplicate exercise is added, the API returns:

```json
{
  "error": "The Exercise is already part of this workout."
}
```

Status:

```text
409 Conflict
```

---

# 📋 Endpoint Summary

| Method | Endpoint                                                           | Description                      |
| ------ | ------------------------------------------------------------------ | -------------------------------- |
| GET    | `/`                                                                | Check whether the API is running |
| GET    | `/workouts`                                                        | Get all workouts                 |
| GET    | `/workouts/<id>`                                                   | Get a single workout             |
| POST   | `/workouts`                                                        | Create a workout                 |
| DELETE | `/workouts/<id>`                                                   | Delete a workout                 |
| GET    | `/exercises`                                                       | Get all exercises                |
| GET    | `/exercises/<id>`                                                  | Get a single exercise            |
| POST   | `/exercises`                                                       | Create an exercise               |
| DELETE | `/exercises/<id>`                                                  | Delete an exercise               |
| POST   | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout     |

---

# 📦 Dependencies

The project dependencies are managed using Pipenv and are listed in the `Pipfile`.

The main dependencies include:

| Dependency       | Description                               |
| ---------------- | ----------------------------------------- |
| Flask            | Web framework used to build the API       |
| Flask-SQLAlchemy | SQLAlchemy integration for Flask          |
| Flask-Migrate    | Database migration management             |
| Marshmallow      | Request validation and data serialization |
| Pytest           | Testing framework                         |

Python version:

```text
Python 3.12
```

---

# 🧪 Testing

The project uses **Pytest** for testing.

The test file is located at:

```text
tests/test_models.py
```

Run the tests from the project root:

```bash
pytest
```

Or using Pipenv:

```bash
pipenv run pytest
```

The tests check model validation rules, including:

* Exercise name must be a string.
* Exercise category must be a string.
* Workout duration must be positive.
* Repetitions must be positive.
* Sets must be positive.

---

# 🛡️ Data Validation

The application uses several layers of validation.

## Marshmallow Validation

Marshmallow validates incoming API requests.

Examples include:

* Required fields
* String length validation
* Positive number validation
* Maximum duration validation
* Date validation

## SQLAlchemy Model Validation

The SQLAlchemy models validate data before it is stored.

Examples include:

* Exercise name validation
* Exercise category validation
* Workout duration validation
* Repetitions validation
* Sets validation
* Exercise duration validation

## Database Constraints

The database also enforces constraints to protect data integrity.

These include:

* Unique workout and exercise combinations
* Positive repetitions
* Positive sets
* Positive exercise duration
* Valid workout duration limits

---

# 🚀 Future Improvements

Possible future improvements include:

* Update workouts using `PATCH`
* Update exercises using `PATCH`
* Add user accounts
* Filter workouts by date
* Filter exercises by category
* Deploy the API to a cloud platform

---

# 👩‍💻 Author

Developed as part of Flask SQLAlchemy project to demonstrate backend API development concepts and practices.

---

# 📄 License

This project is licensed under MIT Licence.
