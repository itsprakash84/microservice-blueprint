package com.enterprise.blueprint.starter.config;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;

/**
 * Configuration properties for Blueprint framework.
 */
@Data
@ConfigurationProperties(prefix = "blueprint")
public class BlueprintProperties {

    private Security security = new Security();
    private Logging logging = new Logging();
    private Observability observability = new Observability();
    private Api api = new Api();

    @Data
    public static class Security {
        private boolean enabled = true;
        private Jwt jwt = new Jwt();
        private Cors cors = new Cors();
    }

    @Data
    public static class Jwt {
        private boolean enabled = true;
        private String secret;
        private long expirationMs = 86400000; // 24 hours
        private String issuer = "blueprint-service";
    }

    @Data
    public static class Cors {
        private boolean enabled = true;
        private String[] allowedOrigins = {"*"};
        private String[] allowedMethods = {"GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"};
        private String[] allowedHeaders = {"*"};
        private boolean allowCredentials = false;
    }

    @Data
    public static class Logging {
        private boolean jsonFormat = true;
        private boolean includeCorrelationId = true;
        private String correlationIdHeader = "X-Correlation-ID";
    }

    @Data
    public static class Observability {
        private boolean enabled = true;
        private Tracing tracing = new Tracing();
        private Metrics metrics = new Metrics();
    }

    @Data
    public static class Tracing {
        private boolean enabled = true;
        private String serviceName = "blueprint-service";
        private double samplingProbability = 1.0;
    }

    @Data
    public static class Metrics {
        private boolean enabled = true;
        private boolean includeCustomMetrics = true;
    }

    @Data
    public static class Api {
        private boolean enabled = true;
        private String title = "Blueprint Microservice API";
        private String description = "API Documentation";
        private String version = "1.0.0";
        private String contactName = "Platform Engineering";
        private String contactEmail = "platform@enterprise.com";
    }
}
