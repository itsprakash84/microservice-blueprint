# Code Quality & API Validation

This framework enforces code quality and API standards automatically during the build process.

## Automated Code Style Enforcement

### Java Code Formatting

**Checkstyle** validates code style during build:
- **Line length**: 120 characters maximum
- **Google Java Style Guide** enforced
- Fails build on violations

**Spotless** can auto-format your code:
```bash
mvn spotless:apply
```

### Build Integration

Code style checks run automatically during:
```bash
mvn clean install
```

To skip style checks (not recommended):
```bash
mvn clean install -Dcheckstyle.skip=true -Dspotless.check.skip=true
```

## OpenAPI Validation

### API Linter Integration

Every service automatically validates OpenAPI specs during build using the [API Linter](https://github.com/itsprakash84/api-linter) tool.

**Installation** (one-time setup):
```bash
cd microservice-blueprint
npm install
```

This installs the API linter as a local dependency.

### Validation Rules

The linter enforces:

1. **Description Quality**
   - Must start with uppercase letter
   - Must end with punctuation (. ! ? :)
   - Minimum 10 characters

2. **Common Field Patterns**
   - `email`: Must have email format
   - `currency_code`: Must match `^[A-Z]{3}$`
   - `created_at`, `updated_at`: Must be date-time format
   - `user_id`, `booking_id`: Consistent naming

3. **Inline Strategy**
   - No external dependencies required
   - Self-contained schemas
   - Microservice-friendly

### Build Integration

OpenAPI validation runs during `mvn clean install`:

```bash
cd user-service
mvn clean install
```

Output:
```
[INFO] --- exec-maven-plugin:3.1.1:exec (validate-openapi) @ user-service ---
✓ OpenAPI Validation Summary
  File: user-service/src/main/resources/openapi/api.yaml
  Status: PASSED
  Errors: 0
  Warnings: 2
```

### Manual Validation

Validate OpenAPI file independently:
```bash
cd microservice-blueprint
node api-linter/bin/api-linter.js user-service/src/main/resources/openapi/api.yaml --strategy=inline
```

With detailed output:
```bash
node api-linter/bin/api-linter.js your-service/src/main/resources/openapi/api.yaml --format=text
```

## Best Practices

### Java Code

✅ **DO:**
- Use constructor injection (not @Autowired)
- Keep lines under 120 characters
- Follow Google Java Style Guide
- Use lombok for boilerplate reduction

❌ **DON'T:**
- Field injection with @Autowired
- Long methods (extract to smaller methods)
- Ignore checkstyle warnings

### OpenAPI Specifications

✅ **DO:**
```yaml
user_id:
  type: string
  format: uuid
  description: Unique identifier for the user in the system.
  example: "550e8400-e29b-41d4-a716-446655440000"

currency_code:
  type: string
  pattern: '^[A-Z]{3}$'
  description: ISO 4217 three-letter currency code.
  example: "USD"
```

❌ **DON'T:**
```yaml
user_id:
  type: string
  description: ID  # Too short

currency_code:
  type: string  # Missing pattern
  description: currency  # Doesn't start with uppercase
```

## Troubleshooting

### Checkstyle Errors

**Problem**: Build fails with "Line is longer than 120 characters"

**Solution**: Break long lines:
```java
// ❌ Before (130 characters)
UserEntity user = userRepository.findByEmailAndStatus(email, Status.ACTIVE).orElseThrow(() -> new ResourceNotFoundException("User not found"));

// ✅ After (multiple lines)
UserEntity user = userRepository
    .findByEmailAndStatus(email, Status.ACTIVE)
    .orElseThrow(() -> new ResourceNotFoundException("User not found"));
```

### OpenAPI Validation Errors

**Problem**: "Description must be at least 10 characters"

**Solution**: Add meaningful descriptions:
```yaml
# ❌ Before
description: User ID

# ✅ After  
description: Unique identifier for the user in the system.
```

**Problem**: "Missing pattern for currency_code"

**Solution**: Add recommended patterns:
```yaml
currency_code:
  type: string
  pattern: '^[A-Z]{3}$'
  description: ISO 4217 three-letter currency code.
```

### Node.js Not Found

**Problem**: `exec-maven-plugin` fails with "node: command not found"

**Solution**: Install Node.js 18+ and ensure it's in PATH:
```bash
node --version  # Should show v18.0.0 or higher
npm --version
```

Or skip OpenAPI validation temporarily:
```bash
mvn clean install -Dexec.skip=true
```

## IDE Integration

### IntelliJ IDEA

**Checkstyle Plugin:**
1. Install "Checkstyle-IDEA" plugin
2. Settings → Tools → Checkstyle
3. Add configuration: `google_checks.xml`
4. Set max line length: 120

**Save Actions Plugin:**
1. Install "Save Actions" plugin
2. Configure to run `mvn spotless:apply` on save

### VS Code

**Extensions:**
1. Install "Checkstyle for Java"
2. Install "Spotless Gradle"
3. Configure auto-format on save

## CI/CD Integration

GitHub Actions example:
```yaml
name: Build and Validate
on: [push, pull_request]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up JDK 21
        uses: actions/setup-java@v3
        with:
          java-version: '21'
          
      - name: Set up Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          
      - name: Install API Linter
        run: npm install
        
      - name: Build with Maven
        run: mvn clean install
```

## References

- [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html)
- [Checkstyle Documentation](https://checkstyle.sourceforge.io/)
- [Spotless Plugin](https://github.com/diffplug/spotless)
- [API Linter Project](https://github.com/itsprakash84/api-linter)
- [API Linter Article](https://dev.to/itsprakash84/building-an-ai-enhanced-api-validator-a-weekend-developers-journey-386a)
