# DarkLMS

## Overview
DarkLMS is a simple full‑stack Learning Management System that lets you manage **Courses**, **Students**, and **Assignments**. The frontend is a single‑page dark‑themed HTML5 app that stores data locally with `localStorage` for quick prototyping, while the backend provides a FastAPI REST API backed by SQLite for persistent storage.

## Setup
### Backend (FastAPI)
1. Install Python 3.9+.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows use `venv\Scripts\activate`
   pip install fastapi uvicorn sqlalchemy pydantic
   ```
3. Save the `backend.py` file (provided in `backendCode`).
4. Run the server:
   ```bash
   uvicorn backend:app --reload
   ```
   The API will be available at `http://127.0.0.1:8000`.

### Frontend (HTML5)
1. Save the `index.html` file (provided in `frontendCode`).
2. Open `index.html` in any modern browser.
3. The UI works out‑of‑the‑box with `localStorage`. To sync with the backend, replace the `apiBaseUrl` constant in the script with the FastAPI URL and uncomment the fetch calls.

## API Guide
| Resource | Endpoints | Description |
|----------|-----------|-------------|
| Courses | `GET /courses`<br>`POST /courses`<br>`GET /courses/{id}`<br>`PUT /courses/{id}`<br>`DELETE /courses/{id}` | Manage course records |
| Students | `GET /students`<br>`POST /students`<br>`GET /students/{id}`<br>`PUT /students/{id}`<br>`DELETE /students/{id}` | Manage student records |
| Assignments | `GET /assignments`<br>`POST /assignments`<br>`GET /assignments/{id}`<br>`PUT /assignments/{id}`<br>`DELETE /assignments/{id}` | Manage assignment records (linked to courses and students) |

All endpoints accept and return JSON. CORS is enabled for any origin.

## Database Schema
See `databaseSchema` for the SQLite schema and sample data.

---
*Enjoy building with DarkLMS!*