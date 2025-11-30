# Troubleshooting Guide

## Common Issues and Solutions

### Docker Issues

#### Issue: "docker: command not found"
**Solution**: 
- Install Docker Desktop from https://www.docker.com/products/docker-desktop
- Ensure Docker daemon is running
- On Linux, add your user to docker group: `sudo usermod -aG docker $USER`

#### Issue: "docker-compose: command not found"
**Solution**:
- Docker Compose is included in Docker Desktop
- On Linux, install separately: `sudo apt-get install docker-compose`
- Or use `docker compose` (newer syntax)

#### Issue: "Cannot connect to Docker daemon"
**Solution**:
- Start Docker Desktop application
- On Linux, start docker service: `sudo systemctl start docker`
- Check Docker socket permissions

#### Issue: "Out of memory" errors
**Solution**:
- Increase Docker Desktop memory allocation
- Stop unused containers: `docker-compose down`
- Remove unused images: `docker system prune`

### Service Issues

#### Issue: Services won't start or keep restarting
**Check**: 
```bash
docker-compose logs <service-name>
```
**Common causes**:
- Port already in use: `sudo lsof -i :<port>`
- Database not ready yet: Wait 10-15 seconds
- Configuration error: Check .env file
- Image build failed: Run `docker-compose build --no-cache`

**Solution**:
```bash
# Restart everything from scratch
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

#### Issue: Specific service failing to start
**Check logs**:
```bash
docker logs <container-name>
```

**Example fixes**:
```bash
# Product Service database connection issues
docker-compose exec postgres pg_isready

# User Service MongoDB issues
docker-compose exec mongodb mongosh --eval "db.runCommand('ping')"

# Analytics Service Redis issues
docker-compose exec redis redis-cli ping
```

### Database Issues

#### Issue: "Connection refused" when accessing database
**Solution**:
1. Verify database container is running: `docker-compose ps`
2. Check network connectivity: `docker network inspect microservices_microservices`
3. Verify credentials in .env file
4. Wait for database to be ready (health check)

#### Issue: "Database does not exist" errors
**Solution**:
```bash
# PostgreSQL
docker exec postgres psql -U postgres -c "CREATE DATABASE product_db;"
docker exec postgres psql -U postgres -c "CREATE DATABASE analytics_db;"

# MongoDB - auto-created on first write
# Just ensure user has proper permissions
```

#### Issue: Data not persisting after restart
**Check**: Are volumes mounted correctly?
```bash
docker-compose exec postgres psql -U postgres -l
```
**Solution**: Verify volumes section in docker-compose.yml

#### Issue: "Too many connections" error
**Solution**:
- Restart the database container
- Increase max_connections in PostgreSQL
- Check for connection leaks in applications

### API Gateway Issues

#### Issue: 502 Bad Gateway errors
**Causes**:
- Upstream service is down: `docker-compose logs nginx-gateway`
- Service not responding to health checks
- Network issue between gateway and service

**Solution**:
```bash
# Test connectivity
docker exec nginx-gateway curl product-service:8001/health
docker exec nginx-gateway curl user-service:8002/health
docker exec nginx-gateway curl analytics-service:8003/health
```

#### Issue: CORS errors in browser console
**Solution**: Check nginx.conf CORS headers
```bash
# In gateway/nginx.conf, ensure CORS headers are set:
add_header 'Access-Control-Allow-Origin' '*' always;
add_header 'Access-Control-Allow-Methods' 'GET, POST, PUT, DELETE, OPTIONS' always;
```

#### Issue: 404 errors on API endpoints
**Solution**: 
- Check nginx routing configuration
- Verify service is responding: `curl http://localhost:8001/api/v1/products`
- Check API gateway logs: `docker logs nginx-gateway`

### Frontend Issues

#### Issue: "Application not loading" at localhost:3000
**Check**:
```bash
docker-compose logs public-website
docker exec public-website curl http://localhost:3000/
```
**Solution**:
- Ensure Next.js build succeeded
- Check next.config.js for errors
- Clear .next folder: `docker-compose exec public-website rm -rf .next`

#### Issue: Admin panel not loading at localhost:4200
**Check**:
```bash
docker-compose logs admin-panel
curl http://localhost:4200/
```
**Solution**:
- Rebuild Angular app: `docker-compose up -d --build admin-panel`
- Check for TypeScript errors in build

#### Issue: API calls from frontend failing
**Solutions**:
1. Check CORS headers from API Gateway
2. Verify API_URL environment variable
3. Check network tab in browser dev tools
4. Ensure authorization token is sent if required

### Development Issues

#### Issue: Hot reload not working in containers
**Solution**: For development, mount source code:
```yaml
# In docker-compose.yml
volumes:
  - ./backend/product-service:/app
```

#### Issue: Changes not reflected in running container
**Solution**:
```bash
# Rebuild and restart
docker-compose up -d --build <service-name>

# Or use docker-compose watch (new feature)
docker-compose watch
```

#### Issue: Port conflicts with other applications
**Solution**: Change port mappings in docker-compose.yml
```yaml
ports:
  - "8001:8001"  # Change first number to unused port
```

### Performance Issues

#### Issue: Slow API responses
**Solutions**:
1. Check database load: `docker stats`
2. Monitor database queries: `docker exec postgres psql -U postgres -d product_db -c "SELECT * FROM pg_stat_statements LIMIT 10;"`
3. Add database indexes
4. Check Redis cache is working

#### Issue: High memory usage
**Solutions**:
- Reduce Docker memory limit: Too high?
- Check for memory leaks in services
- Restart containers: `docker-compose restart`
- Enable memory limits in docker-compose.yml

#### Issue: Slow build times
**Solutions**:
- Use `--no-cache` sparingly
- Leverage Docker layer caching
- Pre-download base images

### Networking Issues

#### Issue: Services can't communicate
**Check**:
```bash
docker network ls
docker network inspect microservices_microservices
```
**Solution**:
```bash
# Services should be on same network
docker-compose down
docker-compose up -d
```

#### Issue: Can't connect to services from host
**Solution**: Use localhost/127.0.0.1 only on host machine
```bash
# Inside container: use service name
# From host: use localhost or 127.0.0.1
```

## Getting Help

### Check Logs
```bash
# All services
docker-compose logs -f

# Specific service with timestamps
docker-compose logs --timestamps <service-name>

# Last 100 lines
docker-compose logs --tail 100

# Follow new logs only
docker-compose logs -f
```

### System Information
```bash
# Docker version
docker version

# Docker system info
docker system info

# Disk space usage
docker system df

# Network issues
docker network ls
docker network inspect <network-name>
```

### Reset Everything
```bash
# Nuclear option - use with caution
docker-compose down -v
docker system prune -a
docker volume prune
docker-compose build --no-cache
docker-compose up -d
```

## Contact and Support

- Check README.md and other documentation
- Search closed GitHub issues
- Review API documentation
- Check service logs
- Try solutions in this guide
- Open new issue if problem persists

## FAQ

**Q: How do I change the port for an application?**
A: Edit docker-compose.yml ports section

**Q: Can I run this on a single server?**
A: Yes, docker-compose is designed for single-host development and simple production

**Q: Do I need Kubernetes?**
A: No, docker-compose works for small to medium scale. Use k8s for large scale

**Q: Can I use this in production?**
A: Yes, but add monitoring, logging, backups, and security configurations

**Q: How do I scale services?**
A: Use docker-compose service replicas or move to Kubernetes

**Q: Is HTTPS supported?**
A: Yes, add SSL certificates to gateway/certs/ and update nginx.conf
