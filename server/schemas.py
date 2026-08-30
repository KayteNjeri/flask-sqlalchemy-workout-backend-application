from marshmallow import Schema, fields, validate, validates_schema, ValidationError

class WorkoutSummarySchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date()
    duration_minutes = fields.Int()
    notes = fields.Str(allow_none=True)

class ExerciseSummarySchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str()
    category = fields.Str()
    equipment_needed = fields.Boolean()

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=3, max=100))
    category = fields.Str(required=True, validate=validate.Length(min=3, max=50))
    equipment_needed = fields.Boolean(required=True)
    workouts = fields.Nested(
        WorkoutSummarySchema,
        many=True,
        dump_only=True
    )

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True, validate=validate.Range(min=1))
    exercise_id = fields.Int(required=True, validate=validate.Range(min=1))
    exercise = fields.Nested(
        ExerciseSummarySchema,
        dump_only=True
    )

    reps = fields.Int(allow_none=True, validate=validate.Range(min=1))
    sets = fields.Int(allow_none=True, validate=validate.Range(min=1))
    duration_seconds = fields.Int(allow_none=True, validate=validate.Range(min=1))

    @validates_schema
    def validate_exercise_data(self, data, **kwargs):
        reps = data.get("reps")
        sets = data.get("sets")
        duration = data.get("duration_seconds")

        #At least one exercise measurement should be provided
        if reps is None and sets is None and duration is None:
            raise ValidationError("Provide reps/sets or duration_seconds")

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True, validate=validate.Range(min=1, max=1440))
    notes = fields.Str(allow_none=True)
    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True, dump_only=True) 