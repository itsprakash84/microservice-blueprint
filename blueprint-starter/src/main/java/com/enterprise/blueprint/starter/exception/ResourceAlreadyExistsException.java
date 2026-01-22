package com.enterprise.blueprint.starter.exception;

/**
 * Exception thrown when a resource already exists (duplicate).
 */
public class ResourceAlreadyExistsException extends RuntimeException {

    public ResourceAlreadyExistsException(String message) {
        super(message);
    }

    public ResourceAlreadyExistsException(String message, Throwable cause) {
        super(message, cause);
    }

    public static ResourceAlreadyExistsException of(String resourceType, Object identifier) {
        return new ResourceAlreadyExistsException(
                String.format("%s with identifier '%s' already exists", resourceType, identifier)
        );
    }
}
