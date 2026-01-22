package com.enterprise.blueprint.starter.observability;

import com.enterprise.blueprint.starter.config.BlueprintProperties;
import io.micrometer.core.instrument.MeterRegistry;
import io.micrometer.core.instrument.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.boot.actuate.autoconfigure.metrics.MeterRegistryCustomizer;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.util.Arrays;

/**
 * Observability configuration for metrics and tracing.
 */
@Configuration
@RequiredArgsConstructor
@ConditionalOnProperty(prefix = "blueprint.observability", name = "enabled", havingValue = "true", matchIfMissing = true)
public class ObservabilityConfiguration {

    private final BlueprintProperties properties;

    @Bean
    public MeterRegistryCustomizer<MeterRegistry> metricsCommonTags() {
        return registry -> registry.config()
                .commonTags(Arrays.asList(
                        Tag.of("service", properties.getObservability().getTracing().getServiceName()),
                        Tag.of("environment", System.getProperty("spring.profiles.active", "default"))
                ));
    }
}
