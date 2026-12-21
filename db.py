"""Κοινό αρχείο: βάση δεδομένων και βοηθητικές συναρτήσεις.
Αλλάζει μόνο αφού συμφωνήσουν και τα τρία μέλη."""
import os
import sqlite3

from flask import jsonify, session

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ktel.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS stops (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS trips (
  id INTEGER PRIMARY KEY,
  from_id INTEGER NOT NULL REFERENCES stops(id),
  to_id   INTEGER NOT NULL REFERENCES stops(id),
  date TEXT NOT NULL,            -- 2027-01-15
  depart TEXT NOT NULL,          -- 09:00
  arrive TEXT NOT NULL,
  price_cents INTEGER NOT NULL,  -- 1250 = 12,50 ευρώ
  seats INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE,    -- πάντα με μικρά γράμματα
  password_hash TEXT NOT NULL,   -- ποτέ ο ίδιος ο κωδικός
  created TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS bookings (
  id INTEGER PRIMARY KEY,
  code TEXT NOT NULL UNIQUE,
  trip_id INTEGER NOT NULL REFERENCES trips(id),
  user_id INTEGER REFERENCES users(id),  -- NULL = κράτηση χωρίς λογαριασμό
  name TEXT NOT NULL,
  email TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'active'
    CHECK (status IN ('active', 'cancelled')),
  created TEXT DEFAULT CURRENT_TIMESTAMP
);
"""


def connect():
    """Ανοίγει τη βάση. Όποιος την ανοίγει, την κλείνει με con.close()."""
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row             # row["name"] αντί για row[1]
    con.execute("PRAGMA foreign_keys = ON")   # η SQLite δεν τα ελέγχει μόνη της
    return con


def init_db():
    """Φτιάχνει όσους πίνακες λείπουν. Δεν σβήνει δεδομένα."""
    con = connect()
    con.executescript(SCHEMA)
    con.close()


def current_user():
    """Ο συνδεδεμένος χρήστης (id, name, email) ή None."""
    user_id = session.get("user_id")
    if user_id is None:
        return None
    con = connect()
    user = con.execute(
        "SELECT id, name, email FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    con.close()
    return user


def error(message, status):
    """Όλα τα σφάλματα έχουν την ίδια μορφή: {"error": "..."}."""
    return jsonify({"error": message}), status
