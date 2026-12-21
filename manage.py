"""Μέλος Γ: αλλαγή και ακύρωση κράτησης."""
from flask import Blueprint

from db import error

manage = Blueprint("manage", __name__)


@manage.post("/api/bookings/lookup")
def lookup():
    # TODO: code, email. 200 {code, trip_id, from, to, date, depart, name, status}
    # Σε επιτυχία ο κωδικός μπαίνει στο session["codes"]
    # (νέα λίστα κάθε φορά: με append το Flask δεν καταλαβαίνει την αλλαγή)
    # 400: λείπει στοιχείο, 404: ίδιο μήνυμα για λάθος κωδικό και λάθος email
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)


@manage.get("/api/bookings/<code>/options")
def options(code):
    # TODO: 200, άλλα μελλοντικά δρομολόγια ίδιας διαδρομής με ελεύθερες θέσεις
    # 401, 404, 403
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)


@manage.put("/api/bookings/<code>")
def change_booking(code):
    # TODO: trip_id. 200 {message}
    # 401, 404, 403, 400: άλλη διαδρομή, 409: γεμάτο ή ακυρωμένη κράτηση
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)


@manage.delete("/api/bookings/<code>")
def cancel_booking(code):
    # TODO: status = 'cancelled', η γραμμή δεν σβήνεται. 200 {message}
    # 401, 404, 403, 409: ήδη ακυρωμένη
    return error("Δεν έχει υλοποιηθεί ακόμα.", 501)
