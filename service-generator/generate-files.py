#!/usr/bin/env python3
import sys
import os
import re
import yaml

def generate_pom(service_dir, group_id, service_name, class_name, enable_redis, database_type):
    """Generate pom.xml file"""
    
    redis_deps = """
        <!-- Redis Cache -->
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-redis</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-cache</artifactId>
        </dependency>""" if enable_redis else ""
    
    db_deps = ""
    if database_type == "postgres":
        db_deps = """
        <!-- PostgreSQL Database -->
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-jpa</artifactId>
        </dependency>
        <dependency>
            <groupId>org.postgresql</groupId>
            <artifactId>postgresql</artifactId>
            <scope>runtime</scope>
        </dependency>
        <dependency>
            <groupId>org.flywaydb</groupId>
            <artifactId>flyway-core</artifactId>
        </dependency>"""
    elif database_type == "mysql":
        db_deps = """
        <!-- MySQL Database -->
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-jpa</artifactId>
        </dependency>
        <dependency>
            <groupId>com.mysql</groupId>
            <artifactId>mysql-connector-j</artifactId>
            <scope>runtime</scope>
        </dependency>
        <dependency>
            <groupId>org.flywaydb</groupId>
            <artifactId>flyway-core</artifactId>
        </dependency>"""
    elif database_type == "mongodb":
        db_deps = """
        <!-- MongoDB Database -->
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-mongodb</artifactId>
        </dependency>"""
    
    pom_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 
         http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>

    <parent>
        <groupId>com.enterprise.blueprint</groupId>
        <artifactId>blueprint-parent</artifactId>
        <version>1.0.0</version>
        <relativePath>../blueprint-parent/pom.xml</relativePath>
    </parent>

    <groupId>{group_id}</groupId>
    <artifactId>{service_name}</artifactId>
    <version>1.0.0-SNAPSHOT</version>
    <packaging>jar</packaging>

    <name>{class_name}</name>
    <description>{class_name} Microservice</description>

    <dependencies>
        <!-- Blueprint Starter -->
        <dependency>
            <groupId>com.enterprise.blueprint</groupId>
            <artifactId>blueprint-starter</artifactId>
        </dependency>

        <!-- Spring Boot Starters -->
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>

        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-validation</artifactId>
        </dependency>
{redis_deps}{db_deps}

        <!-- OpenAPI Tools -->
        <dependency>
            <groupId>org.openapitools</groupId>
            <artifactId>jackson-databind-nullable</artifactId>
        </dependency>

        <!-- Utilities -->
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
            <scope>provided</scope>
        </dependency>

        <dependency>
            <groupId>org.mapstruct</groupId>
            <artifactId>mapstruct</artifactId>
        </dependency>

        <!-- Testing -->
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-test</artifactId>
            <scope>test</scope>
        </dependency>

        <dependency>
            <groupId>com.tngtech.archunit</groupId>
            <artifactId>archunit-junit5</artifactId>
            <scope>test</scope>
        </dependency>
    </dependencies>

    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>

            <plugin>
                <groupId>org.openapitools</groupId>
                <artifactId>openapi-generator-maven-plugin</artifactId>
            </plugin>

            <plugin>
                <groupId>org.jacoco</groupId>
                <artifactId>jacoco-maven-plugin</artifactId>
            </plugin>

            <!-- Code Style: Checkstyle -->
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-checkstyle-plugin</artifactId>
                <version>3.3.1</version>
                <configuration>
                    <configLocation>checkstyle.xml</configLocation>
                    <consoleOutput>true</consoleOutput>
                    <failsOnError>true</failsOnError>
                    <violationSeverity>warning</violationSeverity>
                </configuration>
                <executions>
                    <execution>
                        <id>validate</id>
                        <phase>validate</phase>
                        <goals>
                            <goal>check</goal>
                        </goals>
                    </execution>
                </executions>
            </plugin>

            <!-- Code Formatting: Spotless -->
            <plugin>
                <groupId>com.diffplug.spotless</groupId>
                <artifactId>spotless-maven-plugin</artifactId>
                <version>2.43.0</version>
                <configuration>
                    <java>
                        <googleJavaFormat>
                            <version>1.19.2</version>
                            <style>GOOGLE</style>
                        </googleJavaFormat>
                        <removeUnusedImports />
                        <formatAnnotations />
                    </java>
                </configuration>
                <executions>
                    <execution>
                        <goals>
                            <goal>check</goal>
                        </goals>
                        <phase>compile</phase>
                    </execution>
                </executions>
            </plugin>

            <!-- OpenAPI Validation: Exec Maven Plugin for Node.js -->
            <plugin>
                <groupId>org.codehaus.mojo</groupId>
                <artifactId>exec-maven-plugin</artifactId>
                <version>3.1.1</version>
                <executions>
                    <execution>
                        <id>validate-openapi</id>
                        <phase>validate</phase>
                        <goals>
                            <goal>exec</goal>
                        </goals>
                        <configuration>
                            <executable>node</executable>
                            <arguments>
                                <argument>${{project.basedir}}/../api-linter/bin/api-linter.js</argument>
                                <argument>${{project.basedir}}/src/main/resources/openapi/api.yaml</argument>
                                <argument>--strategy=inline</argument>
                                <argument>--format=summary</argument>
                            </arguments>
                            <successCodes>
                                <successCode>0</successCode>
                                <successCode>1</successCode>
                            </successCodes>
                        </configuration>
                    </execution>
                </executions>
            </plugin>
        </plugins>
    </build>

</project>
'''
    
    with open(f"{service_dir}/pom.xml", 'w') as f:
        f.write(pom_content)
    
    # Copy checkstyle.xml from blueprint-parent
    import shutil
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    checkstyle_source = os.path.join(parent_dir, 'blueprint-parent', 'checkstyle.xml')
    checkstyle_dest = os.path.join(service_dir, 'checkstyle.xml')
    
    if os.path.exists(checkstyle_source):
        shutil.copy(checkstyle_source, checkstyle_dest)
        print(f"[INFO] Copied checkstyle.xml to {service_dir}")
    else:
        print(f"[WARN] checkstyle.xml not found at {checkstyle_source}")

def generate_application_class(service_dir, package_name, package_path, class_name, enable_redis):
    """Generate Application main class"""
    
    caching_import = "import org.springframework.cache.annotation.EnableCaching;\n" if enable_redis else ""
    caching_annotation = "@EnableCaching\n" if enable_redis else ""
    
    app_content = f'''package {package_name};

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
{caching_import}
/**
 * Main application class for {class_name}.
 */
@SpringBootApplication
{caching_annotation}public class {class_name}Application {{

    public static void main(String[] args) {{
        SpringApplication.run({class_name}Application.class, args);
    }}
}}
'''
    
    os.makedirs(f"{service_dir}/src/main/java/{package_path}", exist_ok=True)
    with open(f"{service_dir}/src/main/java/{package_path}/{class_name}Application.java", 'w') as f:
        f.write(app_content)

def parse_openapi_spec(openapi_file):
    """Parse OpenAPI spec to extract API information"""
    try:
        with open(openapi_file, 'r') as f:
            spec = yaml.safe_load(f)
        
        apis = []
        paths = spec.get('paths', {})
        
        for path, methods in paths.items():
            for method, details in methods.items():
                if method.lower() not in ['get', 'post', 'put', 'delete', 'patch']:
                    continue
                
                operation_id = details.get('operationId', '')
                if operation_id:
                    # Extract tag (used for grouping)
                    tags = details.get('tags', ['Default'])
                    tag = tags[0] if tags else 'Default'
                    
                    apis.append({
                        'operationId': operation_id,
                        'method': method.upper(),
                        'path': path,
                        'tag': tag,
                        'summary': details.get('summary', '')
                    })
        
        return apis
    except Exception as e:
        print(f"[WARN] Failed to parse OpenAPI spec: {e}")
        return []

def generate_controller_impl(service_dir, package_name, package_path, apis_by_tag):
    """Generate controller implementations"""
    
    for tag, apis in apis_by_tag.items():
        controller_name = f"{tag}Controller"
        api_interface = f"{tag}Api"
        
        # Build method implementations
        methods = []
        for api in apis:
            operation_id = api['operationId']
            method = api['method']
            
            # Determine return type based on method
            if method == 'DELETE':
                method_impl = f'''    @Override
    public ResponseEntity<Void> {operation_id}() {{
        log.info("Executing {operation_id}");
        {tag.lower()}Service.{operation_id}();
        return ResponseEntity.noContent().build();
    }}
'''
            else:
                method_impl = f'''    @Override
    public ResponseEntity<?> {operation_id}() {{
        log.info("Executing {operation_id}");
        var result = {tag.lower()}Service.{operation_id}();
        return ResponseEntity.ok(result);
    }}
'''
            methods.append(method_impl)
        
        methods_code = "\n".join(methods)
        
        controller_content = f'''package {package_name}.controller;

import com.enterprise.api.{api_interface};
import {package_name}.service.{tag}Service;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.RestController;

/**
 * Controller implementation for {tag} API.
 * Delegates business logic to {tag}Service.
 * Exception handling is provided by GlobalExceptionHandler from blueprint-starter.
 */
@Slf4j
@RestController
@RequiredArgsConstructor
public class {controller_name} implements {api_interface} {{

    private final {tag}Service {tag.lower()}Service;

{methods_code}
}}
'''
        
        controller_dir = f"{service_dir}/src/main/java/{package_path}/controller"
        os.makedirs(controller_dir, exist_ok=True)
        with open(f"{controller_dir}/{controller_name}.java", 'w') as f:
            f.write(controller_content)
        
        print(f"[INFO] Generated {controller_name}")

def generate_service_impl(service_dir, package_name, package_path, apis_by_tag):
    """Generate service interface and implementation"""
    
    for tag, apis in apis_by_tag.items():
        service_name = f"{tag}Service"
        service_impl_name = f"{tag}ServiceImpl"
        
        # Build method signatures
        interface_methods = []
        impl_methods = []
        
        for api in apis:
            operation_id = api['operationId']
            summary = api['summary']
            method = api['method']
            
            # Determine return type
            if method == 'DELETE':
                return_type = "void"
                interface_methods.append(f'''    /**
     * {summary}
     */
    {return_type} {operation_id}();
''')
                
                impl_methods.append(f'''    @Override
    public {return_type} {operation_id}() {{
        log.info("Executing {operation_id}");
        
        // TODO: Implement your business logic here
        // Example:
        // 1. Validate input
        // 2. Find entity in repository
        // 3. Delete entity
        // 4. Return void or throw exception if not found
        
        throw new UnsupportedOperationException("Business logic not implemented for {operation_id}");
    }}
''')
            else:
                return_type = "Object"
                interface_methods.append(f'''    /**
     * {summary}
     */
    {return_type} {operation_id}();
''')
                
                impl_methods.append(f'''    @Override
    public {return_type} {operation_id}() {{
        log.info("Executing {operation_id}");
        
        // TODO: Implement your business logic here
        // Example:
        // 1. Validate input (if any)
        // 2. Process data
        // 3. Call repository if needed
        // 4. Map to DTO and return
        
        throw new UnsupportedOperationException("Business logic not implemented for {operation_id}");
    }}
''')
        
        interface_methods_code = "\n".join(interface_methods)
        impl_methods_code = "\n".join(impl_methods)
        
        # Generate service interface
        service_interface_content = f'''package {package_name}.service;

/**
 * Service interface for {tag} business logic.
 * Implement your business logic in the implementation class.
 */
public interface {service_name} {{

{interface_methods_code}
}}
'''
        
        # Generate service implementation
        service_impl_content = f'''package {package_name}.service;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;

/**
 * Service implementation for {tag} business logic.
 * This is where you implement your business logic.
 * 
 * Common exceptions you can throw:
 * - ResourceNotFoundException (from blueprint-starter): When entity not found
 * - IllegalArgumentException: For validation errors
 * - IllegalStateException: For business rule violations
 */
@Slf4j
@Service
@RequiredArgsConstructor
public class {service_impl_name} implements {service_name} {{

    // Inject your repositories here
    // private final {tag}Repository {tag.lower()}Repository;

{impl_methods_code}
}}
'''
        
        service_dir_path = f"{service_dir}/src/main/java/{package_path}/service"
        os.makedirs(service_dir_path, exist_ok=True)
        
        with open(f"{service_dir_path}/{service_name}.java", 'w') as f:
            f.write(service_interface_content)
        
        with open(f"{service_dir_path}/{service_impl_name}.java", 'w') as f:
            f.write(service_impl_content)
        
        print(f"[INFO] Generated {service_name} and {service_impl_name}")
    
    # Generate domain models and custom exceptions
    generate_domain_models(service_dir, package_name, package_path, apis_by_tag)
    generate_custom_exceptions(service_dir, package_name, package_path)

def generate_domain_models(service_dir, package_name, package_path, apis_by_tag):
    """Generate sample domain entity and DTO"""
    
    for tag in apis_by_tag.keys():
        entity_name = f"{tag}Entity"
        dto_name = f"{tag}DTO"
        
        # Generate Entity
        entity_content = f'''package {package_name}.domain;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;
import java.util.UUID;

/**
 * Domain entity for {tag}.
 * This is a sample entity - modify according to your needs.
 */
@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class {entity_name} {{

    private UUID id;
    private String name;
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;
    
    // TODO: Add your domain fields here
}}
'''
        
        # Generate DTO
        dto_content = f'''package {package_name}.domain;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;
import java.util.UUID;

/**
 * Data Transfer Object for {tag}.
 * Use this to transfer data between layers.
 */
@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class {dto_name} {{

    private UUID id;
    private String name;
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;
    
    // TODO: Add your DTO fields here
    
    /**
     * Convert from entity to DTO
     */
    public static {dto_name} fromEntity({entity_name} entity) {{
        if (entity == null) {{
            return null;
        }}
        return {dto_name}.builder()
                .id(entity.getId())
                .name(entity.getName())
                .createdAt(entity.getCreatedAt())
                .updatedAt(entity.getUpdatedAt())
                .build();
    }}
    
    /**
     * Convert from DTO to entity
     */
    public {entity_name} toEntity() {{
        return {entity_name}.builder()
                .id(this.id)
                .name(this.name)
                .createdAt(this.createdAt)
                .updatedAt(this.updatedAt)
                .build();
    }}
}}
'''
        
        domain_dir = f"{service_dir}/src/main/java/{package_path}/domain"
        os.makedirs(domain_dir, exist_ok=True)
        
        with open(f"{domain_dir}/{entity_name}.java", 'w') as f:
            f.write(entity_content)
        
        with open(f"{domain_dir}/{dto_name}.java", 'w') as f:
            f.write(dto_content)
        
        print(f"[INFO] Generated {entity_name} and {dto_name}")

def generate_custom_exceptions(service_dir, package_name, package_path):
    """Generate custom exception classes"""
    
    # Business exception
    business_exception_content = f'''package {package_name}.exception;

/**
 * Custom business exception.
 * Throw this when a business rule is violated.
 */
public class BusinessException extends RuntimeException {{

    public BusinessException(String message) {{
        super(message);
    }}

    public BusinessException(String message, Throwable cause) {{
        super(message, cause);
    }}
}}
'''
    
    # Validation exception
    validation_exception_content = f'''package {package_name}.exception;

/**
 * Custom validation exception.
 * Throw this when input validation fails.
 */
public class ValidationException extends RuntimeException {{

    public ValidationException(String message) {{
        super(message);
    }}

    public ValidationException(String message, Throwable cause) {{
        super(message, cause);
    }}
}}
'''
    
    exception_dir = f"{service_dir}/src/main/java/{package_path}/exception"
    os.makedirs(exception_dir, exist_ok=True)
    
    with open(f"{exception_dir}/BusinessException.java", 'w') as f:
        f.write(business_exception_content)
    
    with open(f"{exception_dir}/ValidationException.java", 'w') as f:
        f.write(validation_exception_content)
    
    print(f"[INFO] Generated custom exception classes")

def generate_implementations(service_dir, package_name, package_path):
    """Generate controller and service implementations from OpenAPI spec"""
    
    openapi_file = f"{service_dir}/src/main/resources/openapi/api.yaml"
    if not os.path.exists(openapi_file):
        print("[WARN] OpenAPI file not found, skipping implementation generation")
        return
    
    # Parse OpenAPI spec
    apis = parse_openapi_spec(openapi_file)
    if not apis:
        print("[WARN] No APIs found in OpenAPI spec")
        return
    
    # Group APIs by tag
    apis_by_tag = {}
    for api in apis:
        tag = api['tag']
        if tag not in apis_by_tag:
            apis_by_tag[tag] = []
        apis_by_tag[tag].append(api)
    
    # Generate controllers and services
    generate_controller_impl(service_dir, package_name, package_path, apis_by_tag)
    generate_service_impl(service_dir, package_name, package_path, apis_by_tag)

def main():
    if len(sys.argv) < 7:
        print("Usage: generate-files.py <service_dir> <group_id> <service_name> <class_name> <package_name> <package_path> <enable_redis> <database_type> [--generate-impl]")
        sys.exit(1)
    
    service_dir = sys.argv[1]
    group_id = sys.argv[2]
    service_name = sys.argv[3]
    class_name = sys.argv[4]
    package_name = sys.argv[5]
    package_path = sys.argv[6]
    enable_redis = sys.argv[7].lower() == 'true'
    database_type = sys.argv[8] if len(sys.argv) > 8 and sys.argv[8] != '--generate-impl' else ""
    
    # Check if we should generate implementations
    generate_impl = '--generate-impl' in sys.argv
    
    if not generate_impl:
        generate_pom(service_dir, group_id, service_name, class_name, enable_redis, database_type)
        generate_application_class(service_dir, package_name, package_path, class_name, enable_redis)
        print("[INFO] Files generated successfully")
    else:
        # Generate controller and service implementations
        generate_implementations(service_dir, package_name, package_path)
        print("[INFO] Controller and service implementations generated successfully")

if __name__ == "__main__":
    main()
