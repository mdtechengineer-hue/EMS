## Employee Management System (Django)

This module implements an Employee Management System with authentication, a dynamic form builder for employee attributes, AJAX-based CRUD UI, and a JWT-secured REST API.

### 1. Setup

- **Create virtual environment (recommended)**:

```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

- **Install dependencies**:

```bash
pip install -r requirements.txt
```

- **Apply migrations and create superuser**:

```bash
python manage.py migrate
python manage.py createsuperuser
```

- **Run development server**:

```bash
python manage.py runserver
```

### 2. Web Module (Session-based)

- Visit `/accounts/register/` and `/accounts/login/` for registration and login.
- After login:
  - `/employees/forms/builder/` – build the dynamic employee form (add fields, drag & drop order, save).
  - `/employees/create/` – create employee using the dynamic form (AJAX submission).
  - `/employees/list/` – list employees, filter by dynamic labels, edit and delete (delete via AJAX).

### 3. REST API (JWT-based)

- **Auth**:
  - `POST /api/accounts/register/` – register user (`username`, `email`, `password`).
  - `POST /api/token/` – obtain `access` and `refresh` tokens (SimpleJWT).
  - `POST /api/token/refresh/` – refresh access token.

- **Dynamic forms** (authenticated with `Authorization: Bearer <access>`):
  - `GET/POST /api/forms/` – list/create dynamic forms (with nested `fields`).
  - `GET/PUT/PATCH/DELETE /api/forms/{id}/`

- **Employee CRUD**:
  - `GET/POST /api/employees/`
  - `GET/PUT/PATCH/DELETE /api/employees/{id}/`

