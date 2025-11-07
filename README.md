# FastAPI - JWT - Imagekit 

A FastAPI application with JWT authentication, file upload capabilities, and ImageKit.io integration.

## Features

- **JWT-based Authentication**: Secure user registration, login, and authentication using FastAPI Users
- **File Upload**: Upload images and videos to ImageKit.io cloud storage
- **Feed System**: Retrieve uploaded posts in chronological order
- **SQLAlchemy Integration**: Async database operations with SQLite
- **User Management**: Complete user lifecycle management including password reset and email verification

## Tech Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **FastAPI Users**: Pre-built authentication and user management
- **SQLAlchemy**: Async ORM for database operations
- **ImageKit.io**: Cloud-based image and video management
- **SQLite**: Lightweight database (with aiosqlite for async support)
- **JWT**: Token-based authentication

## Prerequisites

- Python 3.11.8 or higher
- ImageKit.io account (for file uploads)

## Installation

1. Clone the repository:
```bash
git clone git@github.com:musman92/fastapi-imagekit.git
cd fastapi-imagekit
```

2. Install dependencies using `uv`:
```bash
uv sync
```

Or using pip:
```bash
pip install -e .
```

3. Set up environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your ImageKit.io credentials:
```
IMAGEKIT_PRIVATE_KEY=your_private_key
IMAGEKIT_PUBLIC_KEY=your_public_key
IMAGEKIT_URL=your_imagekit_url_endpoint
```

## Running the Application

Start the development server:
```bash
uv run ./main.py
```
OR ```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, access the interactive API documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/jwt/login` - Login and receive JWT token
- `POST /auth/jwt/logout` - Logout
- `POST /auth/forgot-password` - Request password reset
- `POST /auth/reset-password` - Reset password
- `POST /auth/request-verify-token` - Request email verification
- `POST /auth/verify` - Verify email

### Users
- `GET /users/me` - Get current user profile
- `PATCH /users/me` - Update current user profile

### Posts
- `POST /upload` - Upload an image or video (requires authentication)
  - Parameters:
    - `file`: Image or video file
    - `caption`: Text caption for the post
  - Returns: Created post with ImageKit.io URL

- `GET /feed` - Get all posts in reverse chronological order (requires authentication)
  - Returns: Array of posts with metadata

### Health Check
- `GET /salam` - Simple health check endpoint

## Project Structure

```
fastapi-p3/
├── app/
│   ├── app.py          # Main FastAPI application and routes
│   ├── db.py           # Database models and configuration
│   ├── users.py        # User authentication setup
│   ├── schemas.py      # Pydantic schemas
│   └── images.py       # ImageKit.io configuration
├── main.py             # Application entry point
├── pyproject.toml      # Project dependencies
└── README.md           # This file
```

## Usage Example

1. **Register a new user:**
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword"
  }'
```

2. **Login:**
```bash
curl -X POST "http://localhost:8000/auth/jwt/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=securepassword"
```

3. **Upload a file:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -F "file=@/path/to/image.jpg" \
  -F "caption=My awesome photo"
```

4. **Get feed:**
```bash
curl -X GET "http://localhost:8000/feed" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## Development

The application uses:
- Hot reload enabled by default in development
- SQLite database stored as `test.db`
- Async operations throughout for better performance

## License



## For Inquery
Feel Free to Contact
musmannadeem92@gmail.com
+92 306 591 8097