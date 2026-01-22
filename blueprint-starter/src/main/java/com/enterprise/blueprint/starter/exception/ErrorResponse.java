package com.enterprise.blueprint.starter.exception;

import lombok.Builder;
import lombok.Value;

import java.time.Instant;
import java.util.List;
import java.util.Map;

/**
 * Standardized error response model.
 */
@Value
@Builder
public class ErrorResponse {
    String timestamp;
    int status;
    String error;
    String message;
    String path;
    String correlationId;
    List<ValidationError> validationErrors;
    Map<String, Object> metadata;

    @Value
    @Builder
    public static class ValidationError {
        String field;
        String message;
        Object rejectedValue;
    }

    public static ErrorResponse of(int status, String error, String message, String path, String correlationId) {
        return ErrorResponse.builder()
                .timestamp(Instant.now().toString())
                .status(status)
                .error(error)
                .message(message)
                .path(path)
                .correlationId(correlationId)
                .build();
    }
}
