# API Core - Python FastAPI Project with MySQL

A well-structured Python REST API built with FastAPI, featuring integrated Swagger/OpenAPI documentation and MySQL database integration.

## 🚀 Features

- **FastAPI Framework**: Modern, fast web framework for building APIs
- **MySQL Database**: SQLAlchemy ORM with MySQL backend
- **Swagger UI**: Interactive API documentation at `/api/docs`
- **ReDoc**: Alternative API documentation at `/api/redoc`
- **Well-Structured**: Organized folder structure following best practices
- **CRUD Operations**: Complete database-backed CRUD for Users and Items
- **Authentication**: Sample auth endpoints with password hashing
- **Pydantic Validation**: Request/response validation with Pydantic models
- **CORS Support**: Configured CORS middleware
- **Environment Configuration**: Easy configuration with `.env` files

## 📁 Project Structure

```
api-core/
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── api.py              # Main API router
│   │       └── endpoints/
│   │           ├── __init__.py
│   │           ├── auth.py         # Authentication endpoints
│   │           ├── users.py        # User CRUD operations (MySQL)
│   │           └── items.py        # Item CRUD operations (MySQL)
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py               # Configuration settings
│   │   └── database.py             # Database connection & session
│   ├── repository/
│   │   ├── __init__.py
│   │   ├── user_repository.py      # User data access layer
│   │   └── item_repository.py      # Item data access layer
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py                 # User SQLAlchemy model
│   │   └── item.py                 # Item SQLAlchemy model
│   └── schemas/
│       ├── __init__.py
│       ├── auth.py                 # Auth schemas
│       ├── user.py                 # User schemas
│       └── item.py                 # Item schemas
### Prerequisites
- Python 3.8+
- MySQL Server 8.0+ installed and running
- pip package manager

### Setup Steps

1. **Clone the repository** (if applicable):
   ```bash
   cd /Users/phuongtran/Documents/VB2/Python/doan/api-core
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate     # On Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up MySQL database**:
   ```bash
   # Login to MySQL
   mysql -u root -p
   
   # Create database
   CREATE DATABASE api_core_db;
   
   # Create user (optional, for better security)
   CREATE USER 'api_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON api_core_db.* TO 'api_user'@'localhost';
   FLUSH PRIVILEGES;
   EXIT;
   ```

5. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your MySQL credentials
   ```
   
   Update the `DATABASE_URL` in `.env`:
   ```
   DATABASE_URL="mysql+pymysql://root:your_password@localhost:3306/api_core_db"
   ```

6. **Initialize database tables and sample data**:
   ```bash
   python init_db.py

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

## 🚀 Running the Application

### Development Mode
```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

## 📚 API Documentation

Once the server is running, access the interactive documentation:

- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc
- **OpenAPI JSON**: http://localhost:8000/api/openapi.json

## 🔌 Available Endpoints

### Root Endpoints
- `GET /` - Root endpoint with API info
- `GET /health` - Health check

### Authentication (`/api/v1/auth`)
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/logout` - User logout
- `POST /api/v1/auth/refresh-token` - Refresh access token

### Users (`/api/v1/users`)
- `GET /api/v1/users/` - Get all users (with pagination)
- `GET /api/v1/users/{user_id}` - Get user by ID
- `POST /api/v1/users/` - Create new user
- `PUT /api/v1/users/{user_id}` - Update user
- `DELETE /api/v1/users/{user_id}` - Delete user
- `GET /api/v1/users/search/by-email` - Search users by email

### Items (`/api/v1/items`)
- `GET /api/v1/items/` - Get all items (with pagination & filtering)
- `GET /api/v1/items/{item_id}` - Get item by ID
- `POST /api/v1/items/` - Create new item
- `PUT /api/v1/items/{item_id}` - Update item
- `DELETE /api/v1/items/{item_id}` - Delete item
- `PATCH /api/v1/items/{item_id}/quantity` - Update item quantity

## 🧪 Testing

Run tests using pytest:
```bash
pytest
```

## 📝 Sample Usage

### Login Example
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"usproduction-ready starter structure with MySQL integration. Consider adding:
- JWT authentication implementation with token verification
- User authentication middleware for protected routes
- Database migrations management (Alembic)
- Comprehensive unit and integration tests
- Docker containerization (Dockerfile + docker-compose.yml)
- CI/CD pipeline (GitHub Actions, GitLab CI)
- Advanced logging with log rotation
- Rate limiting and request throttling
- Caching layer (Redis)
- API versioning strategy
- Background task processing (Celery)
- File upload handling
- Email notifications
- WebSocket support for real-time featuresp://localhost:8000/api/v1/items/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 1299.99,
    "quantity": 10,
    "category": "Electronics"
  }'
```

## 🔧 Configuration

Edit the `.env` file to configure:
- Project information
- API prefix and versioning
- CORS allowed origins
- Database connection
- Security settings (JWT secret, token expiration)

## 🌱 Next Steps

This is a starter structure. Consider adding:
- Database integration (SQLAlchemy, MongoDB, etc.)
- JWT authentication implementation
- User authentication middleware
- Database migrations (Alembic)
- Unit and integration tests
- Docker containerization
- CI/CD pipeline
- Logging configuration
- Rate limiting
- Caching (Redis)

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

**Happy Coding! 🎉**
