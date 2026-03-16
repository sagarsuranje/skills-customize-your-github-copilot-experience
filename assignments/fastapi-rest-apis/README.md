# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn how to build a RESTful API using the FastAPI framework. You will define routes, work with request/response models, and make your API self-documenting using OpenAPI.

## 📝 Tasks

### 🛠️ Define a simple REST API

#### Description
Create a FastAPI application that manages a small collection of resources (e.g., tasks, books, or users). Implement endpoints that allow clients to list, retrieve, create, update, and delete resources.

#### Requirements
Completed program should:

- Provide a `GET` endpoint to list all resources and another `GET` endpoint to retrieve a resource by ID
- Provide a `POST` endpoint to create a new resource
- Provide a `PUT` or `PATCH` endpoint to update a resource by ID
- Provide a `DELETE` endpoint to remove a resource by ID

### 🛠️ Add validation and documentation

#### Description
Use Pydantic models to validate incoming request data and shape outgoing responses. Ensure the API is self-documenting and that the OpenAPI UI works.

#### Requirements
Completed program should:

- Use Pydantic models (`BaseModel`) for request and response bodies
- Validate required fields and types for creation/update operations
- Run a FastAPI server and confirm the OpenAPI docs are available at `/docs`

