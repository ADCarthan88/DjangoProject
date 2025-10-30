# 🚀 SWE Showcase - Enterprise Django Architecture

[![CI/CD Pipeline](https://github.com/ADCarthan88/DjangoProject/workflows/CI/CD%20Pipeline/badge.svg)](https://github.com/ADCarthan88/DjangoProject/actions)
[![Code Coverage](https://codecov.io/gh/ADCarthan88/DjangoProject/branch/main/graph/badge.svg)](https://codecov.io/gh/ADCarthan88/DjangoProject)
[![Python Version](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Django Version](https://img.shields.io/badge/django-4.2+-green.svg)](https://djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

> **A production-ready Django application showcasing enterprise-level architecture patterns, modern development practices, and scalable design principles.**

## 🏗️ Architecture Overview

This project demonstrates advanced software engineering concepts through a clean, scalable Django application built with **Domain-Driven Design (DDD)**, **CQRS patterns**, and **Event Sourcing**.

### 🎯 Key Features

- **🏛️ Domain-Driven Design** - Clean separation of business logic and infrastructure
- **⚡ CQRS Implementation** - Command Query Responsibility Segregation for optimal performance
- **📊 Event Sourcing** - Complete audit trail with immutable event logs
- **🔄 Real-time Communications** - WebSocket integration with Django Channels
- **🚀 Async Task Processing** - Celery integration for background jobs
- **📈 Advanced Analytics** - Real-time user engagement tracking
- **🔐 Enterprise Security** - JWT authentication with refresh tokens
- **📱 RESTful API** - Auto-generated OpenAPI documentation
- **🐳 Containerized Deployment** - Docker with multi-stage builds
- **🔍 Observability** - Structured logging with correlation IDs

## 🛠️ Technology Stack

### Core Framework
- **Django 4.2+** - Web framework
- **Django REST Framework** - API development
- **Django Channels** - WebSocket support
- **PostgreSQL** - Primary database
- **Redis** - Caching and message broker

### Async & Background Processing
- **Celery** - Distributed task queue
- **Celery Beat** - Periodic task scheduler
- **ASGI/Uvicorn** - Async server gateway

### Development & Quality
- **pytest** - Testing framework
- **Black** - Code formatting
- **isort** - Import sorting
- **flake8** - Linting
- **mypy** - Type checking
- **pre-commit** - Git hooks

### DevOps & Monitoring
- **Docker** - Containerization
- **GitHub Actions** - CI/CD pipeline
- **Sentry** - Error monitoring
- **Structured Logging** - JSON-formatted logs

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Docker & Docker Compose
- Git

### 1. Clone & Setup
```bash
git clone https://github.com/ADCarthan88/DjangoProject.git
cd DjangoProject

# Install dependencies
make install

# Copy environment configuration
cp .env.example .env
```

### 2. Development Environment
```bash
# Start all services
make docker-up

# Run migrations
make migrate

# Create superuser
make superuser
```

### 3. Access the Application
- **API Documentation**: http://localhost:8000/api/docs/
- **Admin Panel**: http://localhost:8000/admin/
- **Health Check**: http://localhost:8000/api/health/

## 📁 Project Structure

```
src/
├── swe_showcase/           # Django project configuration
│   ├── settings/          # Environment-specific settings
│   ├── asgi.py           # ASGI configuration
│   └── urls.py           # URL routing
├── apps/                  # Domain applications
│   ├── users/            # User management & authentication
│   ├── analytics/        # Event sourcing & analytics
│   └── notifications/    # Real-time notifications
├── core/                 # Shared utilities
│   ├── middleware.py     # Custom middleware
│   └── views.py         # Base views
└── infrastructure/       # External integrations
```

## 🏛️ Architecture Patterns

### Domain-Driven Design (DDD)
```python
# Clean separation of concerns
apps/
├── users/
│   ├── models.py         # Domain entities
│   ├── commands.py       # Write operations
│   ├── queries.py        # Read operations
│   └── services.py       # Business logic
```

### CQRS Implementation
```python
# Command side - Write operations
@dataclass
class CreateUserCommand:
    email: str
    username: str
    password: str

# Query side - Read operations  
class UserQueryHandler:
    def get_user_by_id(self, user_id: str) -> User:
        # Optimized read operations
```

### Event Sourcing
```python
# Immutable event log
class Event(models.Model):
    aggregate_id = models.UUIDField()
    event_type = models.CharField(max_length=100)
    event_data = models.JSONField()
    timestamp = models.DateTimeField(auto_now_add=True)
```

## 🔄 Real-time Features

### WebSocket Integration
```javascript
// Client-side WebSocket connection
const ws = new WebSocket('ws://localhost:8000/ws/notifications/');

ws.onmessage = function(event) {
    const data = JSON.parse(event.data);
    // Handle real-time notifications
};
```

### Background Tasks
```python
# Async task processing
@shared_task
def process_analytics_events():
    # Heavy computation in background
    pass
```

## 📊 API Documentation

The API is fully documented using OpenAPI 3.0 specification:

### Authentication Endpoints
- `POST /api/v1/auth/register/` - User registration
- `POST /api/v1/auth/login/` - JWT token authentication
- `POST /api/v1/auth/refresh/` - Token refresh

### Analytics Endpoints
- `POST /api/v1/analytics/track/session/` - Track user sessions
- `POST /api/v1/analytics/track/pageview/` - Track page views
- `GET /api/v1/analytics/user/stats/` - User analytics data

### Notifications Endpoints
- `GET /api/v1/notifications/list/` - Get user notifications
- `POST /api/v1/notifications/mark-all-read/` - Mark notifications as read

## 🧪 Testing Strategy

### Comprehensive Test Suite
```bash
# Run all tests with coverage
make test

# Run specific test categories
pytest tests/test_users.py -v
pytest tests/test_analytics.py -v
pytest tests/test_notifications.py -v
```

### Test Categories
- **Unit Tests** - Individual component testing
- **Integration Tests** - API endpoint testing
- **WebSocket Tests** - Real-time communication testing
- **Performance Tests** - Load and stress testing

## 🔧 Development Workflow

### Code Quality Automation
```bash
# Format code
make format

# Run linting
make lint

# Pre-commit hooks (automatic)
git commit -m "feat: add new feature"
```

### Git Workflow
1. **Feature branches** - `feature/user-authentication`
2. **Pull requests** - Code review required
3. **Automated testing** - CI/CD pipeline validation
4. **Deployment** - Automatic deployment on merge

## 🐳 Deployment

### Docker Production Build
```bash
# Build production image
docker build -t swe-showcase:latest .

# Run with environment variables
docker run -p 8000:8000 \
  -e DATABASE_URL=postgresql://... \
  -e REDIS_URL=redis://... \
  swe-showcase:latest
```

### Environment Configuration
```bash
# Production settings
export DJANGO_ENV=production
export DATABASE_URL=postgresql://user:pass@host:5432/db
export REDIS_URL=redis://host:6379/0
export SENTRY_DSN=https://...
```

## 📈 Performance & Monitoring

### Observability Features
- **Structured Logging** - JSON-formatted logs with correlation IDs
- **Health Checks** - Database, cache, and service monitoring
- **Error Tracking** - Sentry integration for production monitoring
- **Performance Metrics** - Request timing and analytics

### Caching Strategy
- **Redis Caching** - Query result caching
- **Session Storage** - Redis-backed sessions
- **Channel Layers** - WebSocket message routing

## 🔐 Security Features

### Authentication & Authorization
- **JWT Tokens** - Stateless authentication
- **Refresh Tokens** - Secure token rotation
- **Permission Classes** - Role-based access control

### Security Headers
- **CORS Configuration** - Cross-origin request handling
- **SSL Enforcement** - HTTPS-only in production
- **Security Middleware** - Django security best practices

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Install pre-commit hooks: `make install`
4. Make your changes
5. Run tests: `make test`
6. Submit a pull request

### Code Standards
- **PEP 8** compliance via Black formatting
- **Type hints** required for new code
- **Docstrings** for public methods
- **Test coverage** minimum 80%

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Django Community** - For the excellent framework
- **DDD Patterns** - Eric Evans' Domain-Driven Design principles
- **CQRS Implementation** - Greg Young's event sourcing concepts
- **Modern Python** - Type hints and async/await patterns

---

**Built with ❤️ by [ADCarthan88](https://github.com/ADCarthan88)**

*This project demonstrates enterprise-level Django development practices and serves as a reference implementation for scalable web applications.*