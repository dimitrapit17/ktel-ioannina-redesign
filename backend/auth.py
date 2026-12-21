"""Μέλος Α: λογαριασμοί χρηστών (Εργαστήριο 4)."""
from flask import Blueprint

from db import error

auth = Blueprint("auth", __name__)


@auth.post("/api/register")
def register():
    # TODO: name, email, password. 201 {id, name, email} και session["user_id"]
    # 400: κενό όνομα, λάθος email, κωδικός κάτω από 8 χαρακτήρες
    # 409: το email υπάρχει (σύγκριση με .lower())
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)


@auth.post("/api/login")
def login():
    # TODO: email, password. 200 {id, name, email} και session["user_id"]
    # 401: «Λάθος email ή κωδικός.», ίδιο μήνυμα και στις δύο περιπτώσεις
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)


@auth.post("/api/logout")
def logout():
    # TODO: 200, καθαρίζει το session
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)


@auth.get("/api/me")
def me():
    # TODO: 200 {id, name, email} ή 401, με την current_user() του db.py
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)
