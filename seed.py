"""Φορτώνει τα δοκιμαστικά δεδομένα: python3 seed.py

ΠΡΟΣΟΧΗ: σβήνει ό,τι υπάρχει στη βάση και ξαναρχίζει από την αρχή.
Οι ημερομηνίες μετρούν από σήμερα, άρα ξανατρέξτε το αν παλιώσουν.
Ώρες, τιμές και ονόματα είναι φανταστικά."""
from db import connect, init_db

DATA = """
DELETE FROM bookings;
DELETE FROM trips;
DELETE FROM users;
DELETE FROM stops;

INSERT INTO stops (id, name) VALUES
  (1, 'Ιωάννινα'), (2, 'Αθήνα'), (3, 'Θεσσαλονίκη');

INSERT INTO trips (id, from_id, to_id, date, depart, arrive, price_cents, seats) VALUES
  (1, 1, 2, date('now', 'localtime', '+7 day'), '09:00', '15:00', 4000, 50),
  (2, 1, 2, date('now', 'localtime', '+7 day'), '15:00', '21:00', 4000, 50),
  (3, 1, 3, date('now', 'localtime', '+7 day'), '10:00', '13:30', 3000, 50),
  (4, 1, 2, date('now', 'localtime', '+8 day'), '09:00', '15:00', 4000, 1),
  (5, 2, 1, date('now', 'localtime', '+9 day'), '09:00', '15:00', 4000, 50),
  (6, 3, 1, date('now', 'localtime', '+9 day'), '16:00', '19:30', 3000, 50);

-- Το δρομολόγιο 4 έχει μία θέση και είναι γεμάτο, για τη δοκιμή του 409.
INSERT INTO bookings (code, trip_id, name, email) VALUES
  ('TEST0001', 1, 'Μαρία Δοκιμή', 'maria@example.com'),
  ('TEST0002', 3, 'Νίκος Δοκιμή', 'nikos@example.com'),
  ('TEST0003', 4, 'Ελένη Δοκιμή', 'eleni@example.com');
"""

if __name__ == "__main__":
    init_db()
    con = connect()
    con.executescript("BEGIN;" + DATA + "COMMIT;")
    day = con.execute("SELECT date FROM trips WHERE id = 1").fetchone()["date"]
    con.close()
    print("Έτοιμα τα δοκιμαστικά δεδομένα.")
    print("Δοκιμή αναζήτησης: Ιωάννινα - Αθήνα, " + day + " (2 δρομολόγια)")
