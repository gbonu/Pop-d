# 🍿 Pop'd 

Watchlist is stored in local SQLite database, uses information from TMDB and pre-defined streaming subscriptions, and sends an email notification via Resend when pending movies become available.

---
### Start the web server (FastAPI + Frontend)

```bash
cd "/Users/BONU/Documents/Pop'd"
.venv/bin/uvicorn app.main:app --reload
```

*(If your `.venv` is already activated, `uvicorn app.main:app --reload`)*

### Main Watchlist UI
```bash
open "http://127.0.0.1:8000/"
```

### Interactive API Docs (Swagger UI — test endpoints visually)
```bash
open "http://127.0.0.1:8000/docs"
```

### Alternative API Docs (ReDoc)
```bash
open "http://127.0.0.1:8000/redoc"
```
---

## Testing Scripts

# Run the watchlist checker and send a batch email if any pending movies are available
.venv/bin/python run_checker.py

# Send a test batch email with sample movies
.venv/bin/python app/services/notifier.py

# Test TMDB movie search and watch providers lookup
.venv/bin/python test_tmdb.py
```
