from app import app
from models import db, Workout, Exercise, WorkoutExercise
from datetime import date

with app.app_context():
    db.drop_all()
    db.create_all()

    pushup = Exercise(
        name="Push Up",
        category="Strength",
        equipment_needed=False
    )

    squat = Exercise(
        name="Squat",
        category="Legs",
        equipment_needed=False
    )

    workout = Workout(
        date=date.today(),
        duration_minutes=45,
        notes="Morning session"
    )

    db.session.add_all([pushup, squat, workout])
    db.session.commit()

    link = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=pushup.id,
        reps=15,
        sets=3,
        duration_seconds=60
    )

    db.session.add(link)
    db.session.commit()

    print("Seeded!")