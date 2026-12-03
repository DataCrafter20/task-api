# 🚀 Task API — A Simple RESTful CRUD API

<p align="center">

**Building, documenting, and testing a REST API with Python and FastAPI.**

Developed as part of the **FlyRank AI Backend Engineering Internship — Week 2 | BE-01**

</p>

---

## 📌 Project Overview

The **Task API** is a lightweight RESTful API developed using Python and FastAPI. It provides a simple way to manage tasks through the four fundamental operations of backend development: **Create, Read, Update, and Delete (CRUD).**

The project was built incrementally, starting with a basic HTTP server and progressing towards a fully functional API with request validation, error handling, interactive Swagger documentation, and version-controlled development.

Tasks are stored in an in-memory Python list, allowing the API to perform CRUD operations without requiring an external database.

Beyond implementing the endpoints, this project focuses on understanding how backend applications receive requests, process data, validate user input, return meaningful responses, and communicate through HTTP status codes.

### What can the API do?

- Create new tasks with a title.
- Retrieve all available tasks.
- Retrieve an individual task using its ID.
- Update a task's title, completion status, or both.
- Delete an existing task.
- Validate incoming request data.
- Handle invalid requests and missing task IDs.
- Return meaningful JSON error messages.
- Generate interactive API documentation using Swagger UI.

---

## 🎯 Project Objectives

The main objective was to develop a working backend API while gaining practical experience with the fundamentals of RESTful application development.

The project was designed around the following learning objectives:

1. Understand how HTTP requests and responses work.
2. Build API endpoints using FastAPI.
3. Implement the complete CRUD lifecycle.
4. Validate incoming JSON request data.
5. Handle errors using appropriate HTTP status codes.
6. Work with dynamic URL path parameters.
7. Document and test endpoints using Swagger UI.
8. Use Git to track development progress through meaningful commits.
9. Publish a structured, reproducible project on GitHub.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Main programming language |
| FastAPI 0.165.0 | Backend API framework |
| Uvicorn | ASGI server used to run the application |
| Pydantic | Request data validation |
| Git | Version control |
| GitHub | Source code hosting and project publication |
| Swagger UI | Interactive API documentation and testing |

### Why FastAPI?

FastAPI was selected because it provides a straightforward way to build APIs using Python. It supports automatic request validation, integrates with Pydantic, and generates interactive API documentation from the application code.

This made it suitable for learning how API endpoints, request models, response handling, and documentation work together.

---

## 📁 Project Structure

```text
task-api/
│
├── main.py             # Main application and API endpoints
├── requirements.txt    # Python project dependencies
├── README.md           # Project documentation
├── .gitignore          # Files excluded from version control
│
└── venv/               # Local Python virtual environment 
```
---

## ⚙️ Installation and Setup

Follow these instructions to run the API locally.

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or later.
- Git.
- A code editor such as Visual Studio Code.
- PowerShell or another terminal.

The project was developed and tested using Python 3.14.6 on Windows 10.

### 1. Clone the repository

```bash
git clone https://github.com/DataCrafter20/task-api
```

Navigate into the project directory:

```bash
cd task-api
```

### 2. Create a virtual environment

A virtual environment keeps the project's dependencies separate from other Python projects.

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

### 4. Install dependencies

Install the packages listed in `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

### 5. Start the development server

Run the following command from the directory containing `main.py`:

```bash
uvicorn main:app --reload
```

The API will start locally at:

```text
http://127.0.0.1:8000
```

The `--reload` option automatically restarts the development server when application code changes.

### 6. Open the API documentation

Once the server is running, visit:

**Swagger UI:**

http://127.0.0.1:8000/docs

**ReDoc:**

http://127.0.0.1:8000/redoc

Swagger UI provides an interactive interface for exploring and testing the available API endpoints.

---

## 🔌 API Reference

The API exposes seven endpoints covering general API information, health checks, and task management.

### Endpoint Summary

| HTTP Method | Endpoint | Description | Success Status |
|---|---|---|---|
| GET | `/` | Retrieve API information | 200 OK |
| GET | `/health` | Check API health | 200 OK |
| GET | `/tasks` | Retrieve all tasks | 200 OK |
| GET | `/tasks/{task_id}` | Retrieve a specific task | 200 OK |
| POST | `/tasks` | Create a new task | 201 Created |
| PUT | `/tasks/{task_id}` | Update an existing task | 200 OK |
| DELETE | `/tasks/{task_id}` | Delete an existing task | 204 No Content |

### 1. GET `/` — API Information

Returns basic information about the application.

**Example response:**

```json
{
    "name": "task api",
    "version": "1.0",
    "endpoints": ["/tasks"]
}
```

### 2. GET `/health` — Health Check

Checks whether the API is running.

**Example response:**

```json
{
    "status": "ok"
}
```

### 3. GET `/tasks` — Retrieve All Tasks

Returns all tasks currently stored in memory.

**Example response:**

```json
[
    {
        "id": 1,
        "title": "learn API",
        "done": false
    },
    {
        "id": 2,
        "title": "practise python",
        "done": true
    },
    {
        "id": 3,
        "title": "build CRUD API",
        "done": false
    }
]
```

### 4. GET `/tasks/{task_id}` — Retrieve a Specific Task

Returns an individual task using its unique ID.

**Example request:**

```http
GET /tasks/1
```

**Example response:**

```json
{
    "id": 1,
    "title": "learn API",
    "done": false
}
```

If the requested task does not exist, the API returns:

**HTTP 404 Not Found**

```json
{
    "error": "Task 99 not found"
}
```

### 5. POST `/tasks` — Create a New Task

Creates a new task using a title supplied in the request body.

**Example request:**

```http
POST /tasks
```

**Request body:**

```json
{
    "title": "Complete my assignment"
}
```

The API generates the next available task ID and automatically sets `done` to `false`.

**Example response:**

```json
{
    "id": 4,
    "title": "Complete my assignment",
    "done": false
}
```

**HTTP status:** `201 Created`

**Validation:**

- The title must be provided.
- The title cannot be empty or contain only whitespace.
- Invalid or missing task data returns HTTP 400 with a JSON error message.

### 6. PUT `/tasks/{task_id}` — Update an Existing Task

Updates an existing task using its ID.

The endpoint supports updating the title, completion status, or both.

**Example request:**

```http
PUT /tasks/1
```

**Request body — Update the title:**

```json
{
    "title": "Learn FastAPI properly"
}
```

**Request body — Update completion status:**

```json
{
    "done": true
}
```

**Request body — Update both fields:**

```json
{
    "title": "Complete backend development",
    "done": true
}
```

Only the supplied fields are updated. Other existing task values are preserved.

**Possible responses:**

- `200 OK` — Task successfully updated.
- `400 Bad Request` — Invalid task data.
- `404 Not Found` — Task ID does not exist.

### 7. DELETE `/tasks/{task_id}` — Delete a Task

Removes a task from the in-memory list using its ID.

**Example request:**

```http
DELETE /tasks/1
```

**Successful response:**

```http
204 No Content
```

A successful deletion returns an empty response body.

If the task does not exist, the API returns:

**HTTP 404 Not Found**

```json
{
    "error": "Task 99 not found"
}
```

---

## 📦 Task Data Structure

Each task is represented as a Python dictionary containing three fields:

| Field | Data Type | Description |
|---|---|---|
| `id` | Integer | Unique identifier for the task |
| `title` | String | Description of the task |
| `done` | Boolean | Indicates whether the task is completed |

**Example:**

```json
{
    "id": 1,
    "title": "learn API",
    "done": false
}
```

The initial application state contains three example tasks.

New task IDs are generated using the highest existing ID plus one.

---

## 🛡️ Validation and Error Handling

Input validation and error handling are important parts of building reliable APIs.

This project uses Pydantic models to define and validate incoming task data.

### Task Creation Validation

The `TaskCreate` model requires a title.

A field validator checks whether the title contains meaningful text. Empty strings and whitespace-only values are rejected.

### Task Update Validation

The `TaskUpdate` model allows the title and completion status to be supplied independently.

This allows partial updates without unnecessarily overwriting existing task information.

### Custom Validation Responses

FastAPI's request validation errors are handled using a custom exception handler.

Instead of returning the default HTTP 422 validation response, the application converts request validation failures into HTTP 400 responses with a consistent JSON error structure.

**Example:**

```json
{
    "error": "Invalid task data"
}
```

### HTTP Status Codes

| Status Code | Meaning | Usage |
|---|---|---|
| 200 | OK | Successful retrieval or update |
| 201 | Created | Successful task creation |
| 204 | No Content | Successful task deletion |
| 400 | Bad Request | Invalid or missing task data |
| 404 | Not Found | Requested task does not exist |

---

## 📖 Interactive API Documentation

One of the important parts of this project was documenting the API using FastAPI's automatically generated Swagger UI.

The application includes:

- API title.
- API description.
- Version information.
- Endpoint summaries.
- Endpoint descriptions.
- Request body schemas generated from Pydantic models.
- Interactive request testing through the **Try it out** feature.

Swagger UI allows developers to explore the available endpoints without needing to use a separate API testing application.

**Open Swagger UI:**

http://127.0.0.1:8000/docs

### Testing Through Swagger UI

The CRUD lifecycle can be tested directly through the documentation interface:

1. Retrieve all tasks using `GET /tasks`.
2. Create a new task using `POST /tasks`.
3. Retrieve the newly created task using `GET /tasks/{task_id}`.
4. Update the task using `PUT /tasks/{task_id}`.
5. Delete the task using `DELETE /tasks/{task_id}`.
6. Attempt to retrieve the deleted task to verify the 404 response.

This sequence demonstrates the complete lifecycle of a task.

### Swagger UI Screenshot

The screenshot below is intended to show the API endpoints in the interactive Swagger UI.

![Task API Swagger UI](docs/images/swagger-ui.png)

**Evidence file:** Save your actual Swagger UI screenshot as `docs/images/swagger-ui.png` before publishing this README. The image must be committed to the repository so it appears on GitHub.

---

## 🧪 Testing and Verification

Testing was performed using the interactive Swagger UI interface.

The testing process focused on verifying that each endpoint behaved as expected and returned the appropriate HTTP status code.

### Functional Testing Checklist

| Test | Expected Behaviour |
|---|---|
| Retrieve all tasks | Returns the task list |
| Retrieve an existing task | Returns the requested task |
| Retrieve a nonexistent task | Returns 404 |
| Create a valid task | Returns 201 |
| Create a task without a title | Returns 400 |
| Create a task with an empty title | Returns 400 |
| Update a task title | Updates the title |
| Update task completion status | Updates the `done` value |
| Update a nonexistent task | Returns 404 |
| Delete an existing task | Returns 204 with an empty body |
| Delete a nonexistent task | Returns 404 |

### Testing with cURL

The API can also be tested directly from a terminal.

For example, retrieve all tasks:

```bash
curl -i http://127.0.0.1:8000/tasks
```

A successful request should return an HTTP 200 response and a JSON array containing the tasks.

The `-i` option displays the HTTP response headers alongside the response body.

**Actual terminal evidence**

The assignment requires the real output from a `curl -i` request. Run the command below while the API server is running, then replace the marked block with the complete output from your own terminal (including the HTTP response headers).

```powershell
curl.exe -i http://127.0.0.1:8000/tasks
```

```text
PASTE YOUR ACTUAL curl.exe -i OUTPUT HERE
```

Do not submit the placeholder above as testing evidence. The response must be copied from a successful request to your running API.

---

## 🧠 Development Journey

This project was developed incrementally across six stages.

Each stage introduced a new part of the application, allowing the API to grow from a basic server into a functional CRUD application.

### Stage 0 — Initial Server Setup

The first stage focused on preparing the development environment and running a basic FastAPI application.

**Work completed:**

- Installed Python and FastAPI.
- Created a project directory.
- Created and activated a Python virtual environment.
- Started the application using Uvicorn.
- Verified that the server responded successfully.

**Key learning:** Understanding how to run a local development server and receive an HTTP response.

### Stage 1 — Root and Health Endpoints

The application was extended with two endpoints.

- `GET /` returns general API information.
- `GET /health` confirms that the application is running.

**Key learning:** Creating basic API routes and returning structured JSON responses.

### Stage 2 — Read Operations

An in-memory list was introduced to store example tasks.

The application gained:

- `GET /tasks` to retrieve all tasks.
- `GET /tasks/{task_id}` to retrieve an individual task.

Error handling was added for task IDs that do not exist.

**Key learning:** Working with Python lists, dictionaries, path parameters, loops, and HTTP 404 responses.

### Stage 3 — Create Operations and Validation

The application gained the ability to create new tasks through `POST /tasks`.

Pydantic was introduced to validate incoming request data.

The API also gained custom handling for request validation errors.

**Key learning:** Processing JSON request bodies, generating task IDs, validating user input, and returning HTTP 201 and 400 responses.

### Stage 4 — Full CRUD Functionality

The remaining CRUD operations were implemented.

- `PUT /tasks/{task_id}` updates an existing task.
- `DELETE /tasks/{task_id}` removes a task.

The update operation supports changing individual fields without unnecessarily modifying other task information.

**Key learning:** Updating and deleting data, handling missing resources, and working with partial request data.

### Stage 5 — Swagger UI Documentation

The API was documented using FastAPI's built-in OpenAPI documentation support.

The application was enhanced with a title, description, version, endpoint summaries, and endpoint descriptions.

The Swagger interface was used to test the API and explore its available operations.

**Key learning:** Making an API easier for other developers to understand, explore, and test.

### Stage 6 — Documentation and GitHub Publication

The final stage focused on preparing the project for public access.

This included:

- Preparing the project README.
- Creating a dependency file.
- Reviewing the Git history.
- Creating a public GitHub repository.
- Publishing the completed project.

**Key learning:** Presenting a software project professionally and making it reproducible for other developers.

---

## 🌿 Version Control and Development History

Git was used throughout the development process to track changes and preserve meaningful milestones.

The repository contains seven meaningful commits covering the initial server setup, API development, documentation, and dependencies.

| Stage | Commit Message |
|---|---|
| Stage 0 | `Stage 0: hello server` |
| Stage 1 | `Stage 1: root and health endpoints` |
| Stage 2 | `Stage 2: read endpoints with 404` |
| Stage 3 | `Stage 3: create with validation` |
| Stage 4 | `Stage 4: full CRUD` |
| Stage 5 | `Stage 5: Swagger UI` |
| Stage 6 | `Stage 6: add project documentation and dependencies` |

These commits show the project's progress from initial server setup to complete CRUD functionality, interactive API documentation, and project documentation.

---

## ⚠️ Current Limitations

Although the API implements the required CRUD operations, it is intentionally simple and has some limitations.

### In-memory storage

Tasks are stored in a Python list rather than a persistent database.

This means:

- Task information is lost when the server restarts.
- Data is not shared across separate application instances.
- There is no long-term storage.

### No authentication

The API does not currently include user authentication or authorization.

Anyone with access to the running application can interact with its endpoints.

### No database integration

The project does not use SQLite, PostgreSQL, MySQL, or another database.

The in-memory approach keeps the implementation focused on understanding the fundamentals of API development.

### Limited scope

The application is designed as a learning project rather than a production-ready task management platform.

---

## 🔮 Potential Future Improvements

The project provides a foundation for further backend development.

Possible improvements include:

- Integrating a database for persistent task storage.
- Adding user registration and authentication.
- Introducing user-specific task management.
- Adding filtering and sorting functionality.
- Implementing pagination for larger task collections.
- Adding automated tests using Pytest and FastAPI's TestClient.
- Introducing Docker for easier deployment.
- Deploying the API to a cloud hosting platform.

These improvements would extend the current application beyond its original assignment requirements.

---

## 💡 Key Learning Outcomes

Building this project provided practical experience with the fundamentals of backend development.

Some of the most important concepts explored were:

**1. Understanding REST APIs**

Learning how different HTTP methods represent different operations and how clients communicate with backend applications.

**2. Working with FastAPI**

Building application routes, handling request parameters, processing JSON data, and returning responses.

**3. Data validation**

Using Pydantic models to define expected request structures and reject invalid input.

**4. Error handling**

Returning meaningful errors and using appropriate HTTP status codes when something goes wrong.

**5. API documentation**

Using Swagger UI to make endpoints discoverable and testable.

**6. Version control**

Using Git commits to track the development process and maintain a structured project history.

**7. Incremental development**

Breaking a larger assignment into smaller stages and building functionality progressively.

---

## 👨‍💻 Author

**DataCrafter20**

GitHub: [@DataCrafter20](https://github.com/DataCrafter20)

Developed as part of the **FlyRank AI Backend Engineering Internship — Week 2, Assignment BE-01**.

---

## 📜 Project Status

**Status: Completed**

The Task API implementation and documentation are complete. The project has been published in a public GitHub repository:

**Repository:** https://github.com/DataCrafter20/task-api

The repository includes the FastAPI application, dependency file, README documentation, and Git development history. The required testing evidence (actual `curl -i` output and Swagger UI screenshot) should also be included in this repository before final assignment submission.

**Built with Python, FastAPI, and a commitment to learning backend engineering one stage at a time.**

---

<p align="center">

**⭐ If you find this project useful, feel free to explore the code and learn from the implementation.**

</p>
