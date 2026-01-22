#!/bin/bash

##############################################################################
# Blueprint Service Generator
##############################################################################

set -e

BLUEPRINT_VERSION="1.0.0"
DEFAULT_GROUP_ID="com.enterprise"
ENABLE_REDIS=false
DATABASE_TYPE=""
OPENAPI_FILE=""
INTERACTIVE=true

# Check if running in non-interactive mode (all params provided)
if [ "$#" -ge 1 ]; then
    for arg in "$@"; do
        if [[ "$arg" == --* ]]; then
            continue
        fi
        SERVICE_NAME=$arg
        break
    done
fi

# Parse command-line options first
for arg in "$@"; do
    case $arg in
        --group-id=*)
            GROUP_ID="${arg#*=}"
            ;;
        --redis)
            ENABLE_REDIS=true
            ;;
        --database=*)
            DATABASE_TYPE="${arg#*=}"
            if [[ ! "$DATABASE_TYPE" =~ ^(postgres|mysql|mongodb)$ ]]; then
                echo "[ERROR] Invalid database type: $DATABASE_TYPE"
                exit 1
            fi
            ;;
        --openapi=*)
            OPENAPI_FILE="${arg#*=}"
            if [ ! -f "$OPENAPI_FILE" ]; then
                echo "[ERROR] OpenAPI file not found: $OPENAPI_FILE"
                exit 1
            fi
            ;;
        --non-interactive)
            INTERACTIVE=false
            ;;
    esac
done

# Interactive mode - prompt for required details
if [ "$INTERACTIVE" = true ]; then
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║         Blueprint Microservice Generator v${BLUEPRINT_VERSION}         ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    
    # Service Name
    if [ -z "$SERVICE_NAME" ]; then
        read -p "Enter service name (e.g., user-service, order-service): " SERVICE_NAME
        if [ -z "$SERVICE_NAME" ]; then
            echo "[ERROR] Service name is required!"
            exit 1
        fi
    else
        echo "Service name: $SERVICE_NAME"
    fi
    
    # Group ID
    if [ -z "$GROUP_ID" ]; then
        read -p "Enter group ID [${DEFAULT_GROUP_ID}]: " GROUP_ID
        GROUP_ID=${GROUP_ID:-$DEFAULT_GROUP_ID}
    fi
    
    # OpenAPI File
    if [ -z "$OPENAPI_FILE" ]; then
        echo ""
        echo "OpenAPI Specification:"
        echo "  1) Use existing OpenAPI file (recommended for API-first development)"
        echo "  2) Use default template (you'll customize it later)"
        read -p "Choose option [1/2]: " openapi_choice
        
        if [ "$openapi_choice" = "1" ]; then
            while true; do
                read -p "Enter path to OpenAPI file: " OPENAPI_FILE
                if [ -z "$OPENAPI_FILE" ]; then
                    echo "[WARN] No file specified, using default template"
                    break
                elif [ -f "$OPENAPI_FILE" ]; then
                    break
                else
                    echo "[ERROR] File not found: $OPENAPI_FILE"
                    echo "Please enter a valid file path or press Enter to use template"
                fi
            done
        fi
    fi
    
    # Database
    if [ -z "$DATABASE_TYPE" ]; then
        echo ""
        echo "Database support (optional):"
        echo "  1) PostgreSQL"
        echo "  2) MySQL"
        echo "  3) MongoDB"
        echo "  4) None"
        read -p "Choose option [1-4, default: 4]: " db_choice
        
        case $db_choice in
            1) DATABASE_TYPE="postgres" ;;
            2) DATABASE_TYPE="mysql" ;;
            3) DATABASE_TYPE="mongodb" ;;
            *) DATABASE_TYPE="" ;;
        esac
    fi
    
    # Redis
    if [ "$ENABLE_REDIS" = false ]; then
        echo ""
        read -p "Enable Redis cache support? [y/N]: " redis_choice
        if [[ "$redis_choice" =~ ^[Yy]$ ]]; then
            ENABLE_REDIS=true
        fi
    fi
    
    echo ""
    echo "════════════════════════════════════════════════════════════"
    echo "Configuration Summary:"
    echo "════════════════════════════════════════════════════════════"
    echo "  Service Name  : $SERVICE_NAME"
    echo "  Group ID      : $GROUP_ID"
    echo "  OpenAPI File  : ${OPENAPI_FILE:-<using template>}"
    echo "  Database      : ${DATABASE_TYPE:-none}"
    echo "  Redis Cache   : $ENABLE_REDIS"
    echo "════════════════════════════════════════════════════════════"
    echo ""
    read -p "Proceed with generation? [Y/n]: " confirm
    if [[ "$confirm" =~ ^[Nn]$ ]]; then
        echo "[INFO] Generation cancelled"
        exit 0
    fi
elif [ -z "$SERVICE_NAME" ]; then
    echo "[ERROR] Service name is required!"
    echo "Usage: $0 <service-name> [options]"
    echo "Options:"
    echo "  --group-id=<id>        Group ID (default: com.enterprise)"
    echo "  --redis                Enable Redis cache support"
    echo "  --database=<type>      Enable database (postgres|mysql|mongodb)"
    echo "  --openapi=<file>       Path to OpenAPI specification file"
    echo "  --non-interactive      Skip prompts (use defaults/provided options)"
    exit 1
fi

# Set default group ID if not provided
GROUP_ID=${GROUP_ID:-$DEFAULT_GROUP_ID}

# Get paths
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BLUEPRINT_ROOT="$(dirname "$SCRIPT_DIR")"
SERVICE_DIR="$BLUEPRINT_ROOT/$SERVICE_NAME"

# Remove hyphens from service name for package
SERVICE_PACKAGE=$(echo "$SERVICE_NAME" | tr -d '-')
PACKAGE_NAME="${GROUP_ID}.${SERVICE_PACKAGE}"

# Convert package name to path properly
PACKAGE_PATH=$(echo "$PACKAGE_NAME" | tr '.' '/')

# Convert kebab-case to PascalCase
CLASS_NAME=$(echo "$SERVICE_NAME" | awk -F'-' '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) tolower(substr($i,2)); }1' OFS='')

echo "[INFO] Generating service: $SERVICE_NAME"
echo "[INFO] Group ID: $GROUP_ID"
echo "[INFO] Package: $PACKAGE_NAME"
echo "[INFO] Main Class: ${CLASS_NAME}Application"
echo "[INFO] Redis: $ENABLE_REDIS"
echo "[INFO] Database: ${DATABASE_TYPE:-none}"
echo "[INFO] OpenAPI file: ${OPENAPI_FILE:-using template}"

if [ -d "$SERVICE_DIR" ]; then
    echo "[ERROR] Service already exists: $SERVICE_DIR"
    exit 1
fi

# Create directories
echo "[INFO] Creating directory structure..."
mkdir -p "$SERVICE_DIR/src/main/java/$PACKAGE_PATH"/{api,config,controller,service,domain,exception}
[ -n "$DATABASE_TYPE" ] && mkdir -p "$SERVICE_DIR/src/main/java/$PACKAGE_PATH/repository"
[ "$ENABLE_REDIS" = true ] && mkdir -p "$SERVICE_DIR/src/main/java/$PACKAGE_PATH/cache"
mkdir -p "$SERVICE_DIR/src/main/resources/openapi"
mkdir -p "$SERVICE_DIR/src/test/java/$PACKAGE_PATH"/{controller,service,integration,architecture}
[ -n "$DATABASE_TYPE" ] && mkdir -p "$SERVICE_DIR/src/test/java/$PACKAGE_PATH/repository"
mkdir -p "$SERVICE_DIR/src/test/resources"
[ -n "$DATABASE_TYPE" ] && [ "$DATABASE_TYPE" != "mongodb" ] && mkdir -p "$SERVICE_DIR/src/main/resources/db/migration"

# Generate pom.xml and Application class using Python helper
echo "[INFO] Generating files..."
python3 "$SCRIPT_DIR/generate-files.py" "$SERVICE_DIR" "$GROUP_ID" "$SERVICE_NAME" "$CLASS_NAME" "$PACKAGE_NAME" "$PACKAGE_PATH" "$ENABLE_REDIS" "$DATABASE_TYPE"

# Copy OpenAPI specification
echo "[INFO] Setting up OpenAPI specification..."
if [ -n "$OPENAPI_FILE" ]; then
    cp "$OPENAPI_FILE" "$SERVICE_DIR/src/main/resources/openapi/api.yaml"
    echo "[INFO] Using custom OpenAPI file: $OPENAPI_FILE"
else
    cp "$BLUEPRINT_ROOT/openapi-template/openapi-template.yaml" "$SERVICE_DIR/src/main/resources/openapi/api.yaml"
    echo "[INFO] Using default OpenAPI template"
fi

# Generate .gitignore
cat > "$SERVICE_DIR/.gitignore" << 'GITEOF'
# Maven
target/
*.iml
.idea/
.vscode/
.DS_Store
GITEOF

# Generate controller and service implementations if OpenAPI file provided
if [ -n "$OPENAPI_FILE" ]; then
    echo "[INFO] Generating controller and service implementations..."
    python3 "$SCRIPT_DIR/generate-files.py" "$SERVICE_DIR" "$GROUP_ID" "$SERVICE_NAME" "$CLASS_NAME" "$PACKAGE_NAME" "$PACKAGE_PATH" "$ENABLE_REDIS" "$DATABASE_TYPE" "--generate-impl"
fi

echo "[INFO] ✓ Service $SERVICE_NAME created successfully!"
echo ""
echo "Generated structure:"
echo "  - Main application class"
echo "  - OpenAPI specification"
if [ -n "$OPENAPI_FILE" ]; then
    echo "  - Controller implementations (skeleton)"
    echo "  - Service interfaces and implementations (for business logic)"
    echo ""
    echo "Note: API models and interfaces will be generated when you run 'mvn generate-sources'"
fi
echo ""
echo "Next steps:"
echo "1. cd $SERVICE_NAME"
if [ -z "$OPENAPI_FILE" ]; then
    echo "2. Customize src/main/resources/openapi/api.yaml"
    echo "3. Run 'mvn generate-sources' to generate API interfaces"
    echo "4. Implement controllers and services"
    echo "5. Run 'mvn spring-boot:run'"
else
    echo "2. Run 'mvn generate-sources' to generate API models and interfaces"
    echo "3. Implement business logic in service classes (src/main/java/.../service/)"
    echo "4. Run 'mvn clean install'"
    echo "5. Run 'mvn spring-boot:run'"
fi
