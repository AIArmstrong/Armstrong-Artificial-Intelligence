# Hearth & Home Website - Multi-stage Docker Build
# Production-ready HTTPS configuration with Nginx

# Stage 1: Development/Build Stage
FROM node:18-alpine AS development

# Set working directory
WORKDIR /app

# Install dependencies for development
RUN apk add --no-cache \
    curl \
    openssl \
    bash

# Create package.json for any build tools if needed
COPY package*.json ./
RUN npm install 2>/dev/null || echo "No package.json found, skipping npm install"

# Copy source code
COPY . .

# Create necessary directories
RUN mkdir -p assets/images/testimonials assets/images/hero

# Stage 2: Production Stage with Nginx
FROM nginx:1.25-alpine AS production

# Install required packages
RUN apk add --no-cache \
    openssl \
    curl \
    bash \
    && rm -rf /var/cache/apk/*

# Create www-data user and group if they don't exist
RUN addgroup -g 1000 -S www-data && \
    adduser -u 1000 -D -S -G www-data www-data

# Create SSL directory
RUN mkdir -p /etc/nginx/ssl

# Generate self-signed SSL certificate for development
# In production, replace with real SSL certificates
RUN openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
    -keyout /etc/nginx/ssl/hearth-home.key \
    -out /etc/nginx/ssl/hearth-home.crt \
    -subj "/C=US/ST=Texas/L=Austin/O=Hearth & Home/OU=IT/CN=localhost"

# Set proper permissions for SSL files
RUN chmod 600 /etc/nginx/ssl/hearth-home.key && \
    chmod 644 /etc/nginx/ssl/hearth-home.crt

# Copy website files
COPY --from=development /app /usr/share/nginx/html

# Remove default nginx config
RUN rm /etc/nginx/conf.d/default.conf

# Copy custom nginx configuration
COPY nginx.conf /etc/nginx/nginx.conf
COPY site.conf /etc/nginx/conf.d/site.conf

# Create nginx cache directories
RUN mkdir -p /var/cache/nginx/client_temp \
             /var/cache/nginx/proxy_temp \
             /var/cache/nginx/fastcgi_temp \
             /var/cache/nginx/uwsgi_temp \
             /var/cache/nginx/scgi_temp

# Set proper permissions
RUN chown -R www-data:www-data /usr/share/nginx/html \
                               /var/cache/nginx \
                               /var/log/nginx && \
    chmod -R 755 /usr/share/nginx/html

# Create startup script
RUN cat > /docker-entrypoint.sh << 'EOF'
#!/bin/bash
set -e

# Print startup info
echo "🏠 Starting Hearth & Home Website Server..."
echo "📅 $(date)"
echo "🌐 HTTPS Server will be available at: https://localhost:8443"
echo "🔒 HTTP will redirect to HTTPS"
echo ""

# Test nginx configuration
nginx -t

# Start nginx
echo "✅ Starting Nginx..."
exec nginx -g "daemon off;"
EOF

RUN chmod +x /docker-entrypoint.sh

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f https://localhost:8443/health || exit 1

# Create health endpoint
RUN echo '<!DOCTYPE html><html><body><h1>Hearth & Home - Healthy</h1><p>Status: OK</p></body></html>' \
    > /usr/share/nginx/html/health

# Expose ports
EXPOSE 80 443 8443

# Set entrypoint
ENTRYPOINT ["/docker-entrypoint.sh"]

# Labels for better maintainability
LABEL maintainer="Hearth & Home IT Team" \
      version="1.0.0" \
      description="Hearth & Home Real Estate Investment Website" \
      build-date="2024-08-07"