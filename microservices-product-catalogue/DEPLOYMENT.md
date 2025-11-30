# Project Deployment Guide

## Prerequisites

- Docker Desktop (v24+) with Docker Compose v2.20+
- Minimum 8GB RAM, 10GB disk space
- Port 80, 443, 3000, 4200, 5432, 27017, 6379 available

## Quick Start - Development

### 1. Clone and Setup

```bash
cd microservices-product-catalogue
cp .env.example .env
```

### 2. Start Services

```bash
docker-compose up -d
```

### 3. Wait for All Services to Be Healthy

```bash
docker-compose ps
```

All services should show `healthy` status.

### 4. Access Applications

- **API Gateway**: http://localhost
- **Public Website**: http://localhost:3000
- **Admin Panel**: http://localhost:4200
- **Product API Docs**: http://localhost:8001/api/v1/docs
- **User API Docs**: http://localhost:8002/docs
- **Analytics API Docs**: http://localhost:8003/api/v1/docs

### 5. Seed Initial Data

```bash
curl -X POST http://localhost:8001/api/v1/products/seed
```

## Database Access

### PostgreSQL

```bash
docker exec -it postgres psql -U postgres -d product_db
```

### MongoDB

```bash
docker exec -it mongodb mongosh -u admin -p mongo_password
```

### Redis

```bash
docker exec -it redis redis-cli -a redis_password
```

## Testing the APIs

### Create Admin User

```bash
curl -X POST http://localhost/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "admin123",
    "firstName": "Admin",
    "lastName": "User"
  }'
```

### Login

```bash
curl -X POST http://localhost/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "admin123"
  }'
```

### Get All Products

```bash
curl http://localhost/api/v1/products
```

### Track an Event

```bash
curl -X POST http://localhost/api/v1/analytics/track \
  -H "Content-Type: application/json" \
  -d '{
    "event_type": "view",
    "product_id": 1,
    "user_id": "user123",
    "metadata": {"page": "products"}
  }'
```

## Stopping Services

```bash
# Stop all services
docker-compose down

# Stop and remove all data (volumes)
docker-compose down -v

# Stop a specific service
docker-compose stop product-service
```

## Viewing Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f product-service

# Last 100 lines
docker-compose logs --tail=100 user-service
```

## Restarting Services

```bash
# Restart all
docker-compose restart

# Restart specific service
docker-compose restart analytics-service

# Rebuild and restart
docker-compose up -d --build product-service
```

## Production Deployment

### 1. Build Images

```bash
docker-compose build
```

### 2. Tag Images for Docker Hub

```bash
docker tag microservices-product-catalogue-product-service yourusername/product-service:latest
docker tag microservices-product-catalogue-product-service yourusername/product-service:v1.0.0
docker tag microservices-product-catalogue-user-service yourusername/user-service:latest
docker tag microservices-product-catalogue-user-service yourusername/user-service:v1.0.0
docker tag microservices-product-catalogue-analytics-service yourusername/analytics-service:latest
docker tag microservices-product-catalogue-analytics-service yourusername/analytics-service:v1.0.0
docker tag microservices-product-catalogue-admin-panel yourusername/admin-panel:latest
docker tag microservices-product-catalogue-admin-panel yourusername/admin-panel:v1.0.0
docker tag microservices-product-catalogue-public-website yourusername/public-website:latest
docker tag microservices-product-catalogue-public-website yourusername/public-website:v1.0.0
docker tag microservices-product-catalogue-nginx-gateway yourusername/nginx-gateway:latest
docker tag microservices-product-catalogue-nginx-gateway yourusername/nginx-gateway:v1.0.0
```

### 3. Push to Docker Hub

```bash
docker push yourusername/product-service:latest
docker push yourusername/product-service:v1.0.0
docker push yourusername/user-service:latest
docker push yourusername/user-service:v1.0.0
docker push yourusername/analytics-service:latest
docker push yourusername/analytics-service:v1.0.0
docker push yourusername/admin-panel:latest
docker push yourusername/admin-panel:v1.0.0
docker push yourusername/public-website:latest
docker push yourusername/public-website:v1.0.0
docker push yourusername/nginx-gateway:latest
docker push yourusername/nginx-gateway:v1.0.0
```

### 4. Update docker-compose.prod.yml

Replace `yourusername` with your Docker Hub username, then:

```bash
docker-compose -f docker-compose.prod.yml up -d
```

## Configuration

### Environment Variables

Edit `.env` to configure:

- Database credentials
- JWT secrets
- Service ports
- API URLs
- Redis settings

### Security Checklist

- [ ] Change all default passwords
- [ ] Update JWT_SECRET to a strong value
- [ ] Enable HTTPS/SSL
- [ ] Configure firewall rules
- [ ] Use secrets management in production
- [ ] Set up monitoring and logging
- [ ] Configure rate limiting
- [ ] Implement API authentication
- [ ] Use network policies

## Health Checks

All services include health check endpoints:

```bash
# Product Service
curl http://localhost:8001/health

# User Service
curl http://localhost:8002/health

# Analytics Service
curl http://localhost:8003/health

# API Gateway
curl http://localhost/health
```

## Troubleshooting

### Services Won't Start

```bash
# Check logs
docker-compose logs

# Check if ports are in use
netstat -tulpn | grep LISTEN

# Reset everything
docker-compose down -v
docker-compose up -d
```

### Database Connection Issues

```bash
# Check database is running
docker exec postgres pg_isready

# Check MongoDB
docker exec mongodb mongosh --eval "db.runCommand('ping')"

# Check Redis
docker exec redis redis-cli ping
```

### API Gateway Not Routing

```bash
# Check nginx logs
docker logs nginx-gateway

# Test connection to services
docker exec nginx-gateway curl product-service:8001/health
```

## Performance Tuning

### Increase Worker Processes

Edit `gateway/nginx.conf`:
```nginx
worker_processes auto;  # or specific number
```

### Database Connection Pooling

Configured in service environment variables.

### Caching

Redis is configured for analytics caching with 1-hour TTL.

## Monitoring

### CPU/Memory Usage

```bash
docker stats
```

### Service Status

```bash
docker-compose ps
```

## Backup and Recovery

### Backup Databases

```bash
# PostgreSQL
docker exec postgres pg_dump -U postgres product_db > product_db.sql

# MongoDB
docker exec mongodb mongodump --username admin --password mongo_password --out /backup
```

### Restore Databases

```bash
# PostgreSQL
docker exec -i postgres psql -U postgres < product_db.sql

# MongoDB
docker exec -i mongodb mongorestore --username admin --password mongo_password /backup
```

## Advanced Configuration

### SSL/TLS Certificate

1. Place certificates in `gateway/certs/` directory
2. Update nginx.conf to use them:

```nginx
listen 443 ssl http2;
ssl_certificate /etc/nginx/certs/cert.pem;
ssl_certificate_key /etc/nginx/certs/key.pem;
```

### Custom Domain

Update `gateway/nginx.conf`:
```nginx
server_name yourdomain.com www.yourdomain.com;
```

## Support and Issues

For problems, check:
1. Docker container logs
2. Service health endpoints
3. Database connectivity
4. Network connectivity
5. Firewall rules
