"""Κοινό αρχείο: ξεκινά την εφαρμογή και ενώνει τα κομμάτια των μελών.
Αλλάζει μόνο αφού συμφωνήσουν και τα τρία μέλη."""
import os
import secrets

from flask import Flask, request, send_from_directory
from werkzeug.exceptions import HTTPException

from backend.auth import auth
from backend.bookings import bookings
from backend.manage import manage
from backend.trips import trips
from db import error, init_db

# Ο server δίνει στον browser μόνο ό,τι είναι μέσα στον φάκελο frontend.
# Έτσι δεν μπορεί κανείς να κατεβάσει τη βάση ή τον κώδικα Python.
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend")

app = Flask(__name__, static_folder=None)

# Το κλειδί υπογράφει το cookie της σύνδεσης και δεν γράφεται στο repository.
# Αν δεν οριστεί, φτιάχνεται τυχαίο και οι χρήστες αποσυνδέονται σε κάθε επανεκκίνηση.
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.json.ensure_ascii = False   # ελληνικά αντί για \u03b1 στα JSON

app.register_blueprint(trips)      # Μέλος Α
app.register_blueprint(auth)       # Μέλος Α
app.register_blueprint(bookings)   # Μέλος Β
app.register_blueprint(manage)     # Μέλος Γ

init_db()


@app.get("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/<path:filename>")
def public_file(filename):
    # Η send_from_directory απαντά 404 για ό,τι είναι έξω από τον φάκελο
    return send_from_directory(FRONTEND_DIR, filename)


MESSAGES = {
    400: "Το αίτημα δεν είναι έγκυρο.",
    404: "Δεν βρέθηκε.",
    405: "Η μέθοδος δεν επιτρέπεται.",
    415: "Το αίτημα πρέπει να είναι JSON.",
    500: "Κάτι πήγε στραβά στον server.",
}


@app.errorhandler(HTTPException)
def http_error(e):
    """Στο /api και τα σφάλματα του Flask επιστρέφονται ως JSON."""
    if request.path.startswith("/api/"):
        return error(MESSAGES.get(e.code, "Σφάλμα."), e.code)
    return e


if __name__ == "__main__":
    # use_reloader: ο server ξεκινά ξανά όταν αποθηκεύετε αρχείο .py
    app.run(port=8000, use_reloader=True)
