"""Μέλος Α: αναζήτηση δρομολογίων."""
from flask import Blueprint

from db import error

trips = Blueprint("trips", __name__)


@trips.get("/api/stops")
def list_stops():
    # TODO: 200 [{id, name}]
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)


@trips.get("/api/trips")
def search_trips():
    # TODO: παράμετροι from, to, date από το request.args
    # 200 [{id, from, to, date, depart, arrive, price_cents, seats_left}]
    # 400: λείπει στοιχείο, ίδια αφετηρία και προορισμός, λάθος ή παλιά ημερομηνία
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)
