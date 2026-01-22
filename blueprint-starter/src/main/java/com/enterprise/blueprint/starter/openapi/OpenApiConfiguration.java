package com.enterprise.blueprint.starter.openapi;

import com.enterprise.blueprint.starter.config.BlueprintProperties;
import io.swagger.v3.oas.models.Components;
import io.swagger.v3.oas.models.OpenAPI;
import io.swagger.v3.oas.models.info.Contact;
import io.swagger.v3.oas.models.info.Info;
import io.swagger.v3.oas.models.security.SecurityRequirement;
import io.swagger.v3.oas.models.security.SecurityScheme;
import lombok.RequiredArgsConstructor;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

/**
 * OpenAPI configuration with standard setup.
 */
@Configuration
@RequiredArgsConstructor
@ConditionalOnProperty(prefix = "blueprint.api", name = "enabled", havingValue = "true", matchIfMissing = true)
public class OpenApiConfiguration {

    private final BlueprintProperties properties;

    @Bean
    public OpenAPI customOpenAPI() {
        return new OpenAPI()
                .info(new Info()
                        .title(properties.getApi().getTitle())
                        .description(properties.getApi().getDescription())
                        .version(properties.getApi().getVersion())
                        .contact(new Contact()
                                .name(properties.getApi().getContactName())
                                .email(properties.getApi().getContactEmail())
                        )
                )
                .components(new Components()
                        .addSecuritySchemes("bearer-jwt", new SecurityScheme()
                                .type(SecurityScheme.Type.HTTP)
                                .scheme("bearer")
                                .bearerFormat("JWT")
                                .in(SecurityScheme.In.HEADER)
                                .name("Authorization")
                        )
                )
                .addSecurityItem(new SecurityRequirement().addList("bearer-jwt"));
    }
}
