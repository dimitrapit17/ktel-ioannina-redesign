# Δρομολόγια Ιωαννίνων

Νέα έκδοση τριών εργασιών του ιστότοπου του ΚΤΕΛ Ιωαννίνων: αναζήτηση δρομολογίου, κράτηση, αλλαγή ή ακύρωση. Φοιτητική εργασία για το μάθημα Αξιολόγηση Συστημάτων και Διεπαφών, με φανταστικά δεδομένα.

## Εκκίνηση

```bash
pip install -r requirements.txt && python3 seed.py
python3 server.py
```

Η εφαρμογή ανοίγει στη θύρα 8000 (στο Codespace: καρτέλα Ports).

Το `python3 seed.py` φορτώνει τα δοκιμαστικά δεδομένα και **σβήνει όσα υπάρχουν**. Οι ημερομηνίες μετρούν από σήμερα, οπότε ξανατρέξτε το αν παλιώσουν.

Κατά την ανάπτυξη ορίστε κλειδί, για να μην αποσυνδέεστε σε κάθε αποθήκευση:

```bash
export SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
```

## Δομή φακέλων

```
server.py          ξεκινά την εφαρμογή
db.py              σχήμα βάσης και βοηθητικές συναρτήσεις
seed.py            δοκιμαστικά δεδομένα
backend/           διαδρομές API: trips.py, auth.py, bookings.py, manage.py
frontend/          οι σελίδες .html
frontend/css/      style.css
frontend/js/       τα αρχεία JavaScript
```

Ο server δίνει στον browser μόνο ό,τι είναι μέσα στο `frontend/`. Εκεί δεν μπαίνει τίποτα που δεν πρέπει να δει ο χρήστης.

## Ποιος αλλάζει ποια αρχεία

| Μέλος | `backend/` | `frontend/` | `frontend/js/` | Branch |
| --- | --- | --- | --- | --- |
| Α | `trips.py`, `auth.py` | `index.html`, `login.html`, `register.html` | `search.js`, `account.js` | `anazitisi-logariasmoi` |
| Β | `bookings.py` | `kratisi.html`, `kratiseis.html` | `booking.js`, `my-bookings.js` | `kratisi` |
| Γ | `manage.py` | `diaxeirisi.html` | `manage.js` | `allagi-akyrosi` |

Κοινά, αλλάζουν μόνο μετά από συμφωνία: `server.py`, `db.py`, `seed.py`, `frontend/css/style.css`, `requirements.txt`, `.gitignore`, `README.md`.

## Συμβόλαιο API

Όλα τα σφάλματα επιστρέφονται ως `{"error": "μήνυμα στα ελληνικά"}`. Όσες διαδρομές δεν έχουν γραφτεί ακόμα απαντούν 501.

| Μέλος | Μέθοδος | Διαδρομή | Σώμα (JSON) | Επιτυχία | Σφάλματα |
| --- | --- | --- | --- | --- | --- |
| Α | GET | `/api/stops` | – | 200 `[{id, name}]` | – |
| Α | GET | `/api/trips?from=&to=&date=` | – | 200 `[{id, from, to, date, depart, arrive, price_cents, seats_left}]` | 400 |
| Α | POST | `/api/register` | name, email, password | 201 `{id, name, email}` | 400, 409 |
| Α | POST | `/api/login` | email, password | 200 `{id, name, email}` | 401 |
| Α | POST | `/api/logout` | – | 200 | – |
| Α | GET | `/api/me` | – | 200 `{id, name, email}` | 401 |
| Β | GET | `/api/trips/<id>` | – | 200, ίδια πεδία με την αναζήτηση | 404 |
| Β | POST | `/api/bookings` | trip_id, name, email | 201 `{code}` | 400, 404, 409 (γεμάτο) |
| Β | GET | `/api/my-bookings` | – | 200 `[{code, from, to, date, depart, status}]` | 401 |
| Γ | POST | `/api/bookings/lookup` | code, email | 200 `{code, trip_id, from, to, date, depart, name, status}` | 400, 404 |
| Γ | GET | `/api/bookings/<code>/options` | – | 200, άλλα δρομολόγια της ίδιας διαδρομής | 401, 403, 404 |
| Γ | PUT | `/api/bookings/<code>` | trip_id | 200 `{message}` | 400, 401, 403, 404, 409 |
| Γ | DELETE | `/api/bookings/<code>` | – | 200 `{message}` | 401, 403, 404, 409 (ήδη ακυρωμένη) |

Στην αναζήτηση, τα `from` και `to` του αιτήματος είναι id στάσεων. Στις απαντήσεις είναι ονόματα.

## Δοκιμαστικά δεδομένα

- Δρομολόγια 1 και 2: Ιωάννινα – Αθήνα σε 7 ημέρες. Δρομολόγιο 4: γεμάτο.
- Κρατήσεις: `TEST0001` (maria@example.com), `TEST0002` (nikos@example.com), `TEST0003` (eleni@example.com).
