"""Μέλος Β: κράτηση εισιτηρίου και «Οι κρατήσεις μου»."""
from flask import Blueprint

from db import error

bookings = Blueprint("bookings", __name__)


@bookings.get("/api/trips/<int:trip_id>")
def get_trip(trip_id):
    # TODO: 200 {id, from, to, date, depart, arrive, price_cents, seats_left} ή 404
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)


@bookings.post("/api/bookings")
def create_booking():
    # TODO: trip_id, name, email. 201 {code}
    # Με σύνδεση, name και email έρχονται από την current_user() και μπαίνει user_id
    # 400: λάθος στοιχεία, 404: δεν υπάρχει το δρομολόγιο, 409: γεμάτο
    # Έλεγχος θέσεων και INSERT στην ίδια συναλλαγή (BEGIN IMMEDIATE)
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)


@bookings.get("/api/my-bookings")
def my_bookings():
    # TODO: 200 [{code, from, to, date, depart, status}] ή 401 χωρίς σύνδεση
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)
