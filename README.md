# Workout Tracker API

## Description
Backend API for tracking workouts and reusable exercises for personal trainers.

## Tech Stack
- Flask
- SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

## Installation

pipenv install
pipenv shell

## Run App

cd server
python app.py

## Run Migrations

export FLASK_APP=app.py
python -m flask db upgrade

## Seed Database

python seed.py

## Endpoints

GET /workouts
GET /workouts/<id>
POST /workouts
DELETE /workouts/<id>

GET /exercises
GET /exercises/<id>
POST /exercises
DELETE /exercises/<id>

POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises