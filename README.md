# DRF Chat App

A real-time chat application built with Django REST Framework, Django Channels, and WebSockets. This application provides a complete backend API for a chat system with user authentication, conversation management, and real-time messaging capabilities.

## Features

- **User Authentication**: JWT-based authentication using Django REST Framework Simple JWT
- **Real-time Messaging**: WebSocket support for instant message delivery
- **Conversation Management**: Create and manage conversations between users
- **File Attachments**: Support for file uploads in messages
- **User Management**: Custom user model with email-based authentication
- **CORS Support**: Cross-origin resource sharing enabled for frontend integration

## Technology Stack

- **Backend**: Django 5.2.6
- **API Framework**: Django REST Framework
- **Authentication**: JWT (JSON Web Tokens)
- **Real-time Communication**: Django Channels with WebSockets
- **Database**: SQLite (development)
- **Message Broker**: Redis (for production WebSocket support)
- **Additional Libraries**:
  - `djoser` - User authentication endpoints
  - `channels` - WebSocket support
  - `channels-redis` - Redis channel layer
  - `corsheaders` - CORS support
  - `rest-framework-simplejwt` - JWT authentication

## Project Structure

```
drf-chat-app/
├── chat/                    # Chat application
│   ├── models.py           # Conversation and Message models
│   ├── views.py            # API views for conversations
│   ├── serializers.py      # Data serializers
│   ├── consumers.py        # WebSocket consumers
│   ├── routing.py          # WebSocket URL routing
│   ├── middleware.py       # JWT authentication middleware
│   └── urls.py             # URL patterns
├── users/                   # User management
│   ├── models.py           # Custom User model
│   ├── views.py            # User API views
│   ├── serializers.py      # User serializers
│   └── urls.py             # User URL patterns
├── drf_chat_app/           # Django project settings
│   ├── settings.py         # Project configuration
│   ├── urls.py             # Main URL configuration
│   └── asgi.py             # ASGI configuration for WebSockets
├── templates/              # HTML templates (empty)
├── db.sqlite3              # SQLite database
└── manage.py               # Django management script
```

## Models

### User Model
- **Email-based authentication**: Uses email as the primary identifier
- **Custom fields**: Extends Django's AbstractUser
- **Required fields**: email, username

### Conversation Model
- **Participants**: `initiator` and `receiver` (both User instances)
- **Timestamps**: Automatic start time tracking
- **Relationships**: Links to multiple messages

### Message Model
- **Content**: Text messages with optional file attachments
- **Sender**: User who sent the message
- **Conversation**: Links to parent conversation
- **Attachments**: File upload support
- **Timestamps**: Automatic timestamp tracking

## API Endpoints

### Authentication Endpoints
- `POST /auth/users/` - User registration
- `POST /auth/users/me/` - Get current user
- `POST /auth/jwt/create/` - Login (get JWT tokens)
- `POST /auth/jwt/refresh/` - Refresh JWT token
- `POST /auth/jwt/verify/` - Verify JWT token

### Chat Endpoints
- `GET /chat/` - List user's conversations
- `POST /chat/start/` - Start a new conversation
- `GET /chat/{conversation_id}/` - Get specific conversation with messages

### User Endpoints
- `GET /users/` - List all users

### WebSocket Endpoints
- `ws://localhost:8000/ws/chat/{user_id}/` - Real-time chat WebSocket

## Installation and Setup

### Prerequisites
- Python 3.8+
- Redis server (for WebSocket support)
- pip (Python package manager)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd drf-chat-app
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django
   pip install djangorestframework
   pip install djangorestframework-simplejwt
   pip install djoser
   pip install channels
   pip install channels-redis
   pip install django-cors-headers
   pip install daphne
   ```

4. **Set up Redis** (for WebSocket support)
   ```bash
   # On macOS with Homebrew
   brew install redis
   brew services start redis
   
   # On Ubuntu/Debian
   sudo apt-get install redis-server
   sudo systemctl start redis
   ```

5. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser** (optional)
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

8. **Start the ASGI server** (for WebSocket support)
   ```bash
   daphne -b 0.0.0.0 -p 8001 drf_chat_app.asgi:application
   ```

## Configuration

### Environment Variables
The application uses the following key settings:

- `SECRET_KEY`: Django secret key (set in settings.py)
- `DEBUG`: Set to `True` for development
- `ALLOWED_HOSTS`: Configure for production deployment
- `CORS_ORIGIN_ALLOW_ALL`: Set to `True` for development

### JWT Configuration
- **Access Token Lifetime**: 60 minutes
- **Refresh Token Lifetime**: 7 days
- **Algorithm**: HS256

### Redis Configuration
- **Host**: 127.0.0.1
- **Port**: 6379
- **Backend**: channels_redis.core.RedisChannelLayer

## Usage Examples

### 1. User Registration
```bash
curl -X POST http://localhost:8000/auth/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "user123",
    "password": "securepassword"
  }'
```

### 2. User Login
```bash
curl -X POST http://localhost:8000/auth/jwt/create/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword"
  }'
```

### 3. Start a Conversation
```bash
curl -X POST http://localhost:8000/chat/start/ \
  -H "Authorization: JWT <your-jwt-token>" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "otheruser@example.com"
  }'
```

### 4. Get Conversations
```bash
curl -X GET http://localhost:8000/chat/ \
  -H "Authorization: JWT <your-jwt-token>"
```

### 5. WebSocket Connection (JavaScript)
```javascript
const socket = new WebSocket('ws://localhost:8001/ws/chat/123/');
socket.onopen = function(event) {
    console.log('Connected to chat');
};

socket.onmessage = function(event) {
    const data = JSON.parse(event.data);
    console.log('Received message:', data);
};

// Send a message
socket.send(JSON.stringify({
    'message': 'Hello, world!',
    'attachment': null
}));
```

## WebSocket Message Format

### Sending Messages
```json
{
    "message": "Your text message here",
    "attachment": {
        "data": "base64-encoded-file-data",
        "format": "file-extension"
    }
}
```

### Receiving Messages
```json
{
    "id": 1,
    "sender": {
        "id": 1,
        "email": "user@example.com",
        "username": "user123"
    },
    "text": "Your text message here",
    "attachment": "path/to/uploaded/file",
    "timestamp": "2024-01-01T12:00:00Z"
}
```

## Development Notes

### Database
- Uses SQLite for development
- Migrations are included in the `migrations/` directories
- Run `python manage.py migrate` to apply migrations

### Authentication
- JWT tokens are used for API authentication
- WebSocket connections require JWT authentication via middleware
- Tokens are passed in the `Authorization` header as `Bearer <token>`

### CORS Configuration
- CORS is enabled for all origins in development
- Configure `CORS_ALLOWED_ORIGINS` for production

### File Uploads
- File attachments are stored in the `attachments/` directory
- Base64 encoding is used for WebSocket file transfers
- Files are automatically named with random tokens

## Production Deployment

### Required Changes
1. Set `DEBUG = False`
2. Configure `ALLOWED_HOSTS` with your domain
3. Set up a production database (PostgreSQL recommended)
4. Configure Redis for production
5. Set up proper CORS origins
6. Use environment variables for sensitive settings

### Environment Variables
```bash
export SECRET_KEY="your-production-secret-key"
export DEBUG=False
export ALLOWED_HOSTS="yourdomain.com,www.yourdomain.com"
```

## API Documentation

The application provides RESTful API endpoints for:
- User authentication and management
- Conversation creation and retrieval
- Real-time messaging via WebSockets
- File attachment support

All API endpoints require JWT authentication except for user registration and login.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For issues and questions, please create an issue in the repository or contact the development team.
