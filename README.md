# Project Management API (Learning Project)

This is a **FastAPI-based backend API** built for **learning and experimentation purposes**.  
It demonstrates how to design and implement a project management system with modern backend practices including authentication, database integration, environment management, and clean architecture.

---

## ✨ Features

- **User Authentication**
  - Registration & login with **JWT (2-token strategy: access + refresh)**
  - Protected routes for authenticated users

- **Project Management**
  - CRUD operations on projects
  - Each project can contain multiple tasks
  - Task creation, status toggling (completed), and updates

- **Backend Engineering Best Practices**
  - **FastAPI** with async endpoints
  - **MongoDB** integration with `motor[srv]`
  - **JWT authentication** with refresh token strategy
  - **Dependency Injection** for clean architecture
  - **Input validation & output structuring** using Pydantic
  - **Routing with `APIRouter`** (`/auth/...`, `/projects/...`)
  - **Environment management** with `.env` + `config.py` using `pydantic.BaseSettings`
  - Automatic interactive API docs via Swagger / ReDoc

---

## 🛠️ Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) — modern, fast, async web framework
- [Motor](https://motor.readthedocs.io/en/stable/) — async driver for MongoDB
- [JWT](https://jwt.io/) — stateless authentication with access + refresh tokens
- [Pydantic](https://docs.pydantic.dev/) — data validation, settings management, and response modeling
- [Python 3.11+](https://www.python.org/)

---

## 📂 Project Structure

```

.
├── .env                 # Environment variables
├── .gitignore
├── config.py            # Env vars with BaseSettings
├── databases/           # MongoDB connection setup
├── main.py              # App entry point
├── models.py            # Pydantic schemas (Users, Projects, Tasks)
├── requirements.txt
├── routes/              # Routers (auth/, projects/)
├── utils.py             # Helpers (JWT utils, etc.)
├── venv/                # Virtual environment (ignored in git)
└── **pycache**/         # Compiled files

````

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/Andu-alem/project-management-api.git
cd project-management-api
````

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the root directory:

```
MONGODB_URI=mongodb+srv://<user>:<password>@<cluster-url>/projectdb
SECRET_KEY=your_secret_key
```

These variables are loaded via **`config.py`** using **Pydantic `BaseSettings`** for type-safe configuration.

### 5. Run the server

```bash
fastapi dev
```

Visit:

* Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
* ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 🔑 Example API Endpoints

### Authentication

* `POST /auth/register` — register a new user
* `POST /auth/login` — login and receive access + refresh tokens
* `POST /auth/refresh` — refresh expired access token

### Projects

* `POST /projects/` — create a project
* `GET /projects/` — list user’s projects
* `GET /projects/{id}` — get a project by ID
* `PUT /projects/{id}` — update a project
* `DELETE /projects/{id}` — delete a project

### Tasks

* `POST /projects/{id}/tasks` — add task to a project
* `PATCH /projects/{id}/tasks/{task_id}` — toggle or update a task
* `DELETE /projects/{id}/tasks/{task_id}` — delete a task

---

## 📖 Learning Focus

This project is **not production-ready** but is meant as a **hands-on learning exercise** in backend development.
It highlights:

* Designing secure APIs with JWT
* Handling NoSQL data with MongoDB
* Using Pydantic for both **validation** and **configuration management**
* Structuring a FastAPI project with **modular routing** and **dependencies**
* Implementing clean CRUD operations

---

## ✅ Future Improvements

* Role-based access control (RBAC)
* Pagination and filtering on tasks
* Automated testing with `pytest` + `httpx`
* Dockerized deployment
* Real-time updates with WebSockets

---

## 📜 License

This project is open-source and available for learning under the MIT License.

```
