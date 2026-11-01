# NetWatch Monitor

Flask device/network health dashboard with threaded ping checks, SQLAlchemy/PostgreSQL storage, log history, REST endpoint, Docker and GitHub Actions.

## Run locally
- `python -m venv .venv` and activate it; `pip install -r requirements.txt`.
- Copy `.env.example` to `.env` and optionally set a PostgreSQL connection. Default is SQLite for quick start.
- `python -c "from app import app; from monitor import seed_devices; seed_devices(app)"` initializes and seeds.
- `python app.py`, then visit http://localhost:5000.
- Poll button or `POST /api/poll` runs concurrent probes; `GET /api/devices` returns status data.

## Docker
`docker compose up --build`; configure devices in `devices.json`. Docker Compose provides PostgreSQL.

## Tests and CI
`pytest -q`. CI runs pytest on pushes and pull requests. Tests use isolated in-memory SQLite.

## Operations
Polling currently uses ICMP ping; SNMP support is an extension point (configure credentials securely and add a library/adapter). Poll interval config is intended for a scheduler integration; manual polling endpoint is included. Do not poll external networks without authorization. Add retention, access controls and alert SMTP settings before production use.
