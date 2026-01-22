package com.enterprise.blueprint.starter.exception;

/**
 * Exception thrown when a requested resource is not found.
 */
public class ResourceNotFoundException extends RuntimeException {

    public ResourceNotFoundException(String message) {
        super(message);
    }

    public ResourceNotFoundException(String message, Throwable cause) {
        super(message, cause);
    }

    public static ResourceNotFoundException of(String resourceType, Object identifier) {
        return new ResourceNotFoundException(
                String.format("%s with identifier '%s' not found", resourceType, identifier)
        );
    }
}
