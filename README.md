# Microservice Blueprint Framework

Enterprise-grade Spring Boot microservice framework that enforces consistency, security, and dependency governance across all services.

## 🎯 Overview

The Microservice Blueprint Framework provides:

- **Centralized Dependency Management** - Single source of truth for all Spring Boot and library versions
- **Standardized Starter Library** - Pre-configured security, observability, and common functionality
- **OpenAPI-First Development** - Generate type-safe REST APIs from OpenAPI specifications
- **Service Generator** - Interactive tool to scaffold new microservices in seconds
- **Architecture Enforcement** - ArchUnit tests ensure clean architecture patterns

## 🏗️ Architecture

```
microservice-blueprint/
├── blueprint-parent/          # Parent POM with dependency management
├── blueprint-starter/         # Reusable starter library
├── openapi-template/          # Standard OpenAPI specification template
├── service-generator/         # Interactive service generator script
└── example-service/           # Reference implementation
```

### Core Components

#### 1. Blueprint Parent (`blueprint-parent/`)
Maven parent POM that enforces:
- **Java 21** + **Spring Boot 3.2.2** (enforced via Maven Enforcer plugin)
- Centralized dependency versions (Spring Cloud, OpenTelemetry, observability tools)
- Consistent plugin configurations
- Security and compliance settings

#### 2. Blueprint Starter (`blueprint-starter/`)
Spring Boot starter library providing:
- **Security**: JWT authentication, CORS configuration, API key support
- **Observability**: OpenTelemetry tracing, Micrometer metrics, structured logging
- **API Standards**: Global exception handler, correlation ID tracking, rate limiting
- **Health Checks**: Actuator endpoints with security
- **Utilities**: Common validators, converters, and helpers

#### 3. OpenAPI Template (`openapi-template/`)
Standard OpenAPI 3.0 specification template with:
- Consistent API design patterns
- Security schemes (JWT Bearer tokens)
- Standard error responses
- Correlation ID headers
- Pagination patterns

#### 4. Service Generator (`service-generator/`)
Interactive Bash/Python tool to generate new microservices with:
- Complete project structure
- OpenAPI code generation configured
- Controller and service layer scaffolding
- Database support (PostgreSQL, MySQL, MongoDB)
- Redis cache integration
- Test structure (unit, integration, architecture)

## 🚀 Quick Start

### Prerequisites

- **Java 21** (JDK)
- **Maven 3.8+**
- **Node.js 18+** (for OpenAPI validation)
- **Python 3** (for service generator)
- **PyYAML** (install: `pip3 install pyyaml`)

### Initial Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/itsprakash84/microservice-blueprint.git
   cd microservice-blueprint
   ```

2. **Set up API Linter** (for OpenAPI validation)
   
   The framework uses an external [api-linter](https://github.com/itsprakash84/api-linter) for OpenAPI validation. You have two options:
   
   **Option A: Clone and symlink** (Recommended for development)
   ```bash
   # Clone api-linter next to this project
   cd ..
   git clone https://github.com/itsprakash84/api-linter.git
   cd microservice-blueprint
   
   # Create symlink
   ln -s ../api-linter api-linter
   ```
   
   **Option B: npm install** (Alternative)
   ```bash
   npm install
   ```

3. **Build the Framework**
   ```bash
   # Build all modules
   mvn clean install
   ```

   This builds:
   - `blueprint-parent` - Available as parent POM
   - `blueprint-starter` - Available as dependency
   - `example-service` - Reference implementation

## 📦 Generate a New Service

### Interactive Mode (Recommended)

```bash
cd service-generator
./generate-service.sh
```

You'll be prompted for:
1. **Service name** - e.g., `user-service`, `order-service`
2. **Group ID** - Maven group ID (default: `com.enterprise`)
3. **OpenAPI file** - Provide your API spec or use template
4. **Database** - PostgreSQL, MySQL, MongoDB, or none
5. **Redis cache** - Enable caching (Y/n)

### Sample Commands

#### Basic REST Service (No Database)

```bash
./generate-service.sh user-service
```

Then select:
- Group ID: `com.enterprise` (press Enter for default)
- OpenAPI: Option 2 (use template, customize later)
- Database: Option 4 (none)
- Redis: `n`

#### Service with PostgreSQL Database

```bash
./generate-service.sh order-service
```

Then provide:
- Group ID: `com.shop`
- OpenAPI: Option 1, enter path: `../specs/order-api.yaml`
- Database: Option 1 (PostgreSQL)
- Redis: `n`

#### Complete Service with Database and Cache

```bash
./generate-service.sh product-service
```

Then configure:
- Group ID: `com.ecommerce`
- OpenAPI: Option 1, path: `/path/to/product-api.yaml`
- Database: Option 1 (PostgreSQL)
- Redis: `y`

#### Non-Interactive (CI/CD / Automation)

```bash
./generate-service.sh payment-service \
  --group-id=com.fintech \
  --openapi=../specs/payment-api.yaml \
  --database=postgres \
  --redis \
  --non-interactive
```

## 📋 Generated Service Structure

```
my-service/
├── pom.xml                                    # Maven config with blueprint-parent
├── src/
│   ├── main/
│   │   ├── java/com/enterprise/myservice/
│   │   │   ├── MyServiceApplication.java      # Spring Boot main class
│   │   │   ├── controller/
│   │   │   │   └── UserController.java        # REST controllers (implements generated API)
│   │   │   ├── service/
│   │   │   │   ├── UserService.java           # Business logic interface
│   │   │   │   └── UserServiceImpl.java       # Business logic implementation
│   │   │   ├── domain/
│   │   │   │   └── User.java                  # Domain entities
│   │   │   ├── repository/
│   │   │   │   └── UserRepository.java        # JPA repositories (if database enabled)
│   │   │   ├── cache/                         # Cache layer (if Redis enabled)
│   │   │   ├── exception/                     # Custom exceptions
│   │   │   └── config/                        # Configuration classes
│   │   └── resources/
│   │       ├── openapi/
│   │       │   └── api.yaml                   # OpenAPI specification
│   │       ├── application.yml                # Application configuration
│   │       └── db/migration/                  # Flyway migrations (if database)
│   └── test/
│       └── java/com/enterprise/myservice/
│           ├── controller/                    # Controller tests
│           ├── service/                       # Service tests
│           ├── repository/                    # Repository tests (if database)
│           ├── integration/                   # Integration tests
│           └── architecture/                  # ArchUnit architecture tests
└── target/
    └── generated-sources/
        └── openapi/                           # OpenAPI generated code
            └── src/main/java/com/enterprise/api/
                ├── UserApi.java               # Generated API interface
                └── model/
                    ├── User.java              # Generated model
                    ├── CreateUserRequest.java # Generated request DTO
                    └── UpdateUserRequest.java # Generated response DTO
```

## 🔄 OpenAPI-First Development Workflow

### 1. Design Your API

Create an OpenAPI specification (or use the template):

```yaml
# my-api.yaml
openapi: 3.0.3
info:
  title: User Service API
  version: 1.0.0

paths:
  /api/v1/users:
    post:
      tags:
        - User
      operationId: createUser
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateUserRequest'
      responses:
        '201':
          description: User created
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/User'

components:
  schemas:
    CreateUserRequest:
      type: object
      required: [email, name]
      properties:
        email:
          type: string
          format: email
        name:
          type: string
    
    User:
      type: object
      properties:
        id:
          type: string
          format: uuid
        email:
          type: string
        name:
          type: string
        createdAt:
          type: string
          format: date-time
```

### 2. Generate Service

```bash
cd service-generator
./generate-service.sh user-service
```

Provide your OpenAPI file path when prompted.

### 3. Generate API Code

```bash
cd ../user-service
mvn generate-sources
```

This creates:
- `com.enterprise.api.UserApi` - Java interface with method signatures
- `com.enterprise.api.model.User` - User model
- `com.enterprise.api.model.CreateUserRequest` - Request DTO

### 4. View Generated API Interface

```bash
cat target/generated-sources/openapi/src/main/java/com/enterprise/api/UserApi.java
```

You'll see properly typed methods:
```java
@RestController
@Validated
public interface UserApi {
    
    @PostMapping(value = "/api/v1/users", 
                 produces = "application/json", 
                 consumes = "application/json")
    ResponseEntity<User> createUser(
        @Valid @RequestBody CreateUserRequest request
    );
}
```

### 5. Implement Business Logic

The generator creates a controller that implements the API:

```java
// UserController.java (already generated)
@RestController
@RequiredArgsConstructor
public class UserController implements UserApi {
    
    private final UserService userService;
    
    @Override
    public ResponseEntity<User> createUser(CreateUserRequest request) {
        User user = userService.createUser(request);
        return ResponseEntity.status(HttpStatus.CREATED).body(user);
    }
}
```

Now implement the service:

```java
// UserServiceImpl.java (implement TODO sections)
import com.enterprise.api.model.User;
import com.enterprise.api.model.CreateUserRequest;

@Service
@RequiredArgsConstructor
public class UserServiceImpl implements UserService {
    
    private final UserRepository repository;
    
    public User createUser(CreateUserRequest request) {
        // Implement your business logic
        UserEntity entity = new UserEntity();
        entity.setId(UUID.randomUUID());
        entity.setEmail(request.getEmail());
        entity.setName(request.getName());
        entity.setCreatedAt(Instant.now());
        
        UserEntity saved = repository.save(entity);
        return mapToDto(saved);
    }
    
    private User mapToDto(UserEntity entity) {
        User user = new User();
        user.setId(entity.getId());
        user.setEmail(entity.getEmail());
        user.setName(entity.getName());
        user.setCreatedAt(entity.getCreatedAt().toString());
        return user;
    }
}
```

### 6. Build and Run

```bash
mvn clean install
mvn spring-boot:run
```

### 7. Test Your API

```bash
# Health check
curl http://localhost:8080/actuator/health

# Create user
curl -X POST http://localhost:8080/api/v1/users \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","name":"John Doe"}'
```

## 🎨 Key Features

### Built-in Security

All services automatically include:
- JWT authentication via `blueprint-starter`
- API key support
- CORS configuration
- Security headers
- Rate limiting

Configure in `application.yml`:
```yaml
blueprint:
  security:
    jwt:
      enabled: true
      secret: ${JWT_SECRET}
    api-key:
      enabled: false
```

### Code Quality & Standards Enforcement

**Automated validation during every build:**

#### Java Code Style
- **Checkstyle** enforces Google Java Style Guide
- **Line limit**: 120 characters (configurable)
- **Spotless** auto-formats code to standards
- Runs during `mvn clean install`

```bash
# Auto-format code
mvn spotless:apply

# Check style compliance
mvn checkstyle:check
```

#### OpenAPI Validation
- **[API Linter](https://github.com/itsprakash84/api-linter)** validates specs during build
- Enforces description quality (10+ chars, proper punctuation)
- Validates common field patterns (email, currency_code, dates)
- Ensures error responses are defined
- AI-enhanced suggestions (with Gemini API)

```bash
# Manual validation
npm run validate-openapi user-service/src/main/resources/openapi/api.yaml

# Validate during build
mvn clean install  # Automatic validation
```

**Example validation output:**
```
✓ OpenAPI Validation Summary
  File: user-service/src/main/resources/openapi/api.yaml
  Status: PASSED
  Errors: 0
  Warnings: 2

⚠ WARNING: Field 'email' missing example value
⚠ WARNING: Consider adding 429 rate limit response
```

See [CODE_QUALITY.md](CODE_QUALITY.md) for complete documentation.

### Observability

Automatic instrumentation for:
- **Distributed Tracing**: OpenTelemetry with Jaeger/Zipkin
- **Metrics**: Micrometer with Prometheus
- **Logging**: Structured JSON logging with correlation IDs
- **Health Checks**: Liveness and readiness probes

### Exception Handling

All services inherit a centralized `@RestControllerAdvice` from `blueprint-starter` that handles:

**Built-in Exception Types:**
- `ResourceNotFoundException` - 404 Not Found
- `ResourceAlreadyExistsException` - 409 Conflict
- `BusinessValidationException` - 422 Unprocessable Entity
- `ExternalServiceException` - 502 Bad Gateway
- `IllegalArgumentException` - 400 Bad Request
- `MethodArgumentNotValidException` - 400 Bad Request (with field validation details)
- `AccessDeniedException` - 403 Forbidden
- Generic `Exception` - 500 Internal Server Error

**Usage Example:**

```java
import com.enterprise.blueprint.starter.exception.ResourceNotFoundException;
import com.enterprise.blueprint.starter.exception.ResourceAlreadyExistsException;
import com.enterprise.blueprint.starter.exception.BusinessValidationException;

@Service
@RequiredArgsConstructor
public class UserServiceImpl implements UserService {
    
    private final UserRepository repository;
    
    public User getUserById(UUID id) {
        return repository.findById(id)
            .map(this::mapToDto)
            .orElseThrow(() -> ResourceNotFoundException.of("User", id));
    }
    
    public User createUser(CreateUserRequest request) {
        // Check if user already exists
        if (repository.existsByEmail(request.getEmail())) {
            throw ResourceAlreadyExistsException.of("User", request.getEmail());
        }
        
        // Validate business rules
        if (request.getAge() < 18) {
            throw new BusinessValidationException("User must be at least 18 years old");
        }
        
        UserEntity entity = new UserEntity();
        entity.setEmail(request.getEmail());
        entity.setName(request.getName());
        
        UserEntity saved = repository.save(entity);
        return mapToDto(saved);
    }
}
```

**Error Response Format:**

All exceptions return a standardized JSON response:

```json
{
  "timestamp": "2026-01-22T11:32:15.123Z",
  "status": 404,
  "error": "Not Found",
  "message": "User with identifier '123e4567-e89b-12d3-a456-426614174000' not found",
  "path": "/api/v1/users/123e4567-e89b-12d3-a456-426614174000",
  "correlationId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
}
```

For validation errors (422):
```json
{
  "timestamp": "2026-01-22T11:32:15.123Z",
  "status": 400,
  "error": "Bad Request",
  "message": "Validation failed",
  "path": "/api/v1/users",
  "correlationId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "validationErrors": [
    {
      "field": "email",
      "message": "must be a well-formed email address",
      "rejectedValue": "invalid-email"
    },
    {
      "field": "name",
      "message": "must not be blank",
      "rejectedValue": null
    }
  ]
}
```

**Custom Exceptions:**

You can add service-specific exceptions in your service's `exception/` package:

```java
package com.enterprise.userservice.exception;

public class InsufficientCreditsException extends RuntimeException {
    public InsufficientCreditsException(String message) {
        super(message);
    }
}
```

Then add a handler in your service's configuration:

```java
@RestControllerAdvice
public class CustomExceptionHandler {
    
    @ExceptionHandler(InsufficientCreditsException.class)
    public ResponseEntity<ErrorResponse> handleInsufficientCredits(
            InsufficientCreditsException ex,
            HttpServletRequest request) {
        ErrorResponse errorResponse = ErrorResponse.of(
            402,
            "Payment Required",
            ex.getMessage(),
            request.getRequestURI(),
            getCorrelationId(request)
        );
        return ResponseEntity.status(402).body(errorResponse);
    }
}
```

### Architecture Tests

Each generated service includes ArchUnit tests:

```java
@ArchTest
static final ArchRule controllersInControllerPackage =
    classes().that().haveSimpleNameEndingWith("Controller")
        .should().resideInAPackage("..controller..")
        .because("Controllers should be in controller package");
```

### Database Support

Choose from:
- **PostgreSQL** - Includes Spring Data JPA, PostgreSQL driver, Flyway migrations
- **MySQL** - Includes Spring Data JPA, MySQL driver, Flyway migrations
- **MongoDB** - Includes Spring Data MongoDB

### Caching with Redis

Enable Redis for:
- Response caching
- Session storage
- Rate limiting
- Distributed locks

## 📚 Additional Examples

### API with Pagination

```bash
# Generate service
./generate-service.sh product-service

# Edit src/main/resources/openapi/api.yaml
```

```yaml
paths:
  /api/v1/products:
    get:
      operationId: listProducts
      parameters:
        - name: page
          in: query
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          schema:
            type: integer
            default: 20
      responses:
        '200':
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProductPage'
```

### Microservice with Events

```bash
# Generate service with database
./generate-service.sh order-service \
  --database=postgres \
  --non-interactive
```

Add Spring Cloud Stream in `pom.xml` and implement event publishing.

### Multi-Module Service

Generate multiple services:
```bash
./generate-service.sh user-service --database=postgres
./generate-service.sh order-service --database=postgres --redis
./generate-service.sh payment-service --database=postgres
./generate-service.sh notification-service
```

## 🔧 Configuration

### Application Configuration

Each service has `src/main/resources/application.yml`:

```yaml
server:
  port: 8080

spring:
  application:
    name: user-service
  
  # Database (if enabled)
  datasource:
    url: jdbc:postgresql://localhost:5432/userdb
    username: ${DB_USER:postgres}
    password: ${DB_PASSWORD:postgres}
  
  # Redis (if enabled)
  data:
    redis:
      host: ${REDIS_HOST:localhost}
      port: ${REDIS_PORT:6379}

# Blueprint starter configuration
blueprint:
  security:
    jwt:
      enabled: true
      secret: ${JWT_SECRET}
  
  observability:
    tracing:
      enabled: true
      endpoint: ${OTEL_ENDPOINT:http://localhost:4318/v1/traces}
```

### Environment Variables

Common environment variables:
- `DB_USER`, `DB_PASSWORD` - Database credentials
- `REDIS_HOST`, `REDIS_PORT` - Redis connection
- `JWT_SECRET` - JWT signing key
- `OTEL_ENDPOINT` - OpenTelemetry collector endpoint

## 🧪 Testing

Run tests:
```bash
# Unit tests
mvn test

# Integration tests
mvn verify

# With coverage
mvn clean verify jacoco:report
```

## 📖 Documentation

- **OpenAPI UI**: http://localhost:8080/swagger-ui.html
- **API Docs**: http://localhost:8080/v3/api-docs
- **Actuator**: http://localhost:8080/actuator

## 🛠️ Troubleshooting

### Issue: Generated API imports not found

**Solution**: Run `mvn generate-sources` first to generate the OpenAPI code.

```bash
cd my-service
mvn generate-sources
```

### Issue: Service already exists

**Solution**: The generator won't overwrite. Delete or rename the existing service:

```bash
rm -rf ../old-service
```

### Issue: Database connection failed

**Solution**: Ensure database is running and credentials are correct:

```bash
# PostgreSQL
docker run --name postgres -e POSTGRES_PASSWORD=postgres -p 5432:5432 -d postgres:15

# Update application.yml with connection details
```

### Issue: Missing jackson-databind-nullable

**Solution**: This is automatically included. If missing, rebuild:

```bash
cd blueprint-parent
mvn clean install
cd ../my-service
mvn clean compile
```

## 🚢 Deployment

### Docker

Create `Dockerfile`:
```dockerfile
FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
COPY target/user-service-1.0.0.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar"]
```

Build and run:
```bash
mvn clean package
docker build -t user-service:1.0.0 .
docker run -p 8080:8080 user-service:1.0.0
```

### Kubernetes

Generate Kubernetes manifests:
```bash
kubectl create deployment user-service --image=user-service:1.0.0 --dry-run=client -o yaml > k8s-deployment.yaml
kubectl create service clusterip user-service --tcp=8080:8080 --dry-run=client -o yaml > k8s-service.yaml
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Sathya Prakash**
- GitHub: [@itsprakash84](https://github.com/itsprakash84)
- Email: itsprakash84@gmail.com

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/itsprakash84/microservice-blueprint/issues).

## ⭐ Show Your Support

Give a ⭐️ if this project helped you build better microservices!

## 🤝 Contributing

1. Follow the established patterns in `blueprint-starter`
2. Update OpenAPI template for common API patterns
3. Enhance service generator with new features
4. Add architecture tests for new patterns

## 📝 License

[Add your license here]

## 🆘 Support

For issues and questions:
- Check existing documentation
- Review `example-service` for reference implementation
- Examine generated code structure

---

**Built with ❤️ for Enterprise Microservices**
