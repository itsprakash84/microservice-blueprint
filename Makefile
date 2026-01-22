.PHONY: help build test clean run docker-build docker-run install

help:
	@echo "Blueprint Microservice Makefile"
	@echo ""
	@echo "Available targets:"
	@echo "  make install        - Install parent and starter to local Maven repo"
	@echo "  make build          - Build all modules"
	@echo "  make test           - Run tests"
	@echo "  make clean          - Clean all build artifacts"
	@echo "  make generate       - Generate a new service (use SERVICE=name)"
	@echo "  make run-example    - Run example service"
	@echo "  make docker-build   - Build Docker image for example service"
	@echo "  make docker-run     - Run example service in Docker"
	@echo ""

install:
	@echo "Installing blueprint-parent..."
	cd blueprint-parent && mvn clean install
	@echo "Installing blueprint-starter..."
	cd blueprint-starter && mvn clean install
	@echo "✓ Installation complete"

build:
	@echo "Building all modules..."
	mvn clean package -DskipTests
	@echo "✓ Build complete"

test:
	@echo "Running tests..."
	mvn test
	@echo "✓ Tests complete"

clean:
	@echo "Cleaning all modules..."
	mvn clean
	@echo "✓ Clean complete"

generate:
	@if [ -z "$(SERVICE)" ]; then \
		echo "Error: SERVICE parameter required"; \
		echo "Usage: make generate SERVICE=my-service"; \
		exit 1; \
	fi
	@echo "Generating service: $(SERVICE)"
	./service-generator/generate-service.sh $(SERVICE) com.enterprise

run-example:
	@echo "Running example service..."
	cd example-service && mvn spring-boot:run

docker-build:
	@echo "Building example service..."
	cd example-service && mvn clean package -DskipTests
	@echo "Building Docker image..."
	cd example-service && docker build -t example-service:1.0.0 .
	@echo "✓ Docker image built: example-service:1.0.0"

docker-run:
	@echo "Running example service in Docker..."
	cd example-service && docker-compose up -d
	@echo "✓ Service running at http://localhost:8080"
	@echo "  Swagger UI: http://localhost:8080/swagger-ui.html"
	@echo "  Health: http://localhost:8080/actuator/health"

docker-stop:
	@echo "Stopping Docker containers..."
	cd example-service && docker-compose down
	@echo "✓ Containers stopped"

verify-architecture:
	@echo "Running architecture tests..."
	cd example-service && mvn test -Dtest=ArchitectureTests
	@echo "✓ Architecture verification complete"
