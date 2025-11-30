# Architecture Documentation

## Overview

This is a cloud-native microservices architecture for an e-commerce product catalogue system. It demonstrates modern DevOps practices, containerization, and distributed system design patterns.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        NGINX API GATEWAY                        │
│                      (Reverse Proxy, Router)                   │
│                     Port: 80, 443 (SSL/TLS)                    │
└────────────┬───────────────────────────────┬────────────┬──────┘
             │                               │            │
             │                               │            │
    ┌────────▼────────┐          ┌───────────▼─────┐   ┌─▼──────────┐
    │  Admin Panel    │          │ Public Website  │   │ Static App │
    │  (Angular)      │          │ (Next.js)       │   │ (Optional) │
    │  Port: 4200     │          │ Port: 3000      │   │            │
    └────────┬────────┘          └────────┬────────┘   └─────────────┘
             │                           │
             └──────────┬────────────────┘
                        │
        ┌───────────────┼───────────────┐
        │               │               │
   ┌────▼─────┐  ┌─────▼─────┐  ┌──────▼──────┐
   │ Product  │  │ User      │  │ Analytics   │
   │ Service  │  │ Service   │  │ Service     │
   │ (FastAPI)│  │ (Express) │  │ (FastAPI)   │
   │ 8001     │  │ 8002      │  │ 8003        │
   └────┬─────┘  └─────┬─────┘  └──────┬──────┘
        │              │              │
        └──────────────┼──────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
   ┌────▼──────┐  ┌───▼────┐  ┌──────▼──────┐
   │PostgreSQL │  │MongoDB │  │    Redis    │
   │(Products) │  │(Users) │  │   (Cache)   │
   │5432       │  │27017   │  │   6379      │
   └───────────┘  └────────┘  └─────────────┘
```

## Service Details

### Frontend Applications

#### Admin Panel (Angular + Bootstrap)
- **Purpose**: Product and inventory management
- **Port**: 4200
- **Key Features**:
  - Dashboard with analytics
  - Product CRUD operations
  - User management
  - Inventory tracking
  - Sales reports
- **Technologies**: Angular 17+, Bootstrap 5, RxJS
- **Build**: Multi-stage Docker build

#### Public Website (Next.js + Tailwind CSS)
- **Purpose**: Customer-facing catalogue
- **Port**: 3000
- **Key Features**:
  - Product browsing and search
  - Product detail pages
  - Responsive design
  - Server-side rendering
  - Static site generation
- **Technologies**: Next.js 14+, React 18, TailwindCSS
- **Build**: Optimized multi-stage Docker build

### Backend Microservices

#### Product Service (FastAPI)
- **Purpose**: Product management and catalogue
- **Port**: 8001
- **Database**: PostgreSQL
- **Key Endpoints**:
  - GET/POST/PUT/DELETE /api/v1/products
  - GET /api/v1/categories
  - POST /api/v1/products/search
  - POST /api/v1/products/seed
- **Features**:
  - RESTful API design
  - Pydantic validation
  - Async operations
  - SQL Alchemy ORM
  - OpenAPI/Swagger documentation

#### User Service (Node.js/Express)
- **Purpose**: Authentication and user management
- **Port**: 8002
- **Database**: MongoDB
- **Key Endpoints**:
  - POST /api/v1/auth/register
  - POST /api/v1/auth/login
  - GET /api/v1/auth/me
  - GET/PUT /api/v1/users
- **Features**:
  - JWT authentication
  - Bcrypt password hashing
  - Role-based access control
  - Input validation
  - Error handling

#### Analytics Service (FastAPI)
- **Purpose**: Event tracking and reporting
- **Port**: 8003
- **Databases**: PostgreSQL + Redis
- **Key Endpoints**:
  - POST /api/v1/analytics/track
  - GET /api/v1/analytics/dashboard
  - GET /api/v1/analytics/products/{id}
  - GET /api/v1/analytics/trends
- **Features**:
  - Event streaming
  - Real-time analytics
  - Caching with Redis
  - Trend analysis
  - Dashboard metrics

### API Gateway (Nginx)

- **Purpose**: Central routing and orchestration
- **Port**: 80 (HTTP), 443 (HTTPS)
- **Features**:
  - Request routing to microservices
  - Rate limiting
  - CORS handling
  - Gzip compression
  - Health checks
  - Request logging

### Data Layer

#### PostgreSQL
- **Purpose**: Relational data storage
- **Port**: 5432
- **Databases**:
  - `product_db`: Product catalogue
  - `analytics_db`: Analytics events
- **Features**:
  - ACID compliance
  - Relationships and constraints
  - Indexing for performance
  - Connection pooling

#### MongoDB
- **Purpose**: User data storage
- **Port**: 27017
- **Database**: `users_db`
- **Features**:
  - Document-based storage
  - Flexible schema
  - Replica sets for HA
  - Aggregation pipeline

#### Redis
- **Purpose**: Caching layer
- **Port**: 6379
- **Features**:
  - In-memory data store
  - Cache with TTL
  - Session storage
  - Rate limiting counters

## Communication Patterns

### Synchronous Communication
- REST APIs for direct service-to-service communication
- Implemented via HTTP/HTTPS
- Used for real-time operations

### Asynchronous Communication
- Not currently implemented
- Planned for v2.0 using RabbitMQ/Kafka

## Data Flow

### User Registration Flow
1. User submits form on public website
2. Next.js sends request to API Gateway
3. Gateway routes to User Service
4. User Service creates record in MongoDB
5. JWT token returned to frontend
6. Token stored in localStorage

### Product Purchase Flow
1. Customer browses products on public website
2. Product data fetched from Product Service via API Gateway
3. Customer adds product to cart (client-side)
4. Purchase tracked via Analytics Service
5. Analytics aggregates data
6. Admin sees metrics in Admin Panel

### Analytics Flow
1. Events tracked from frontend or backend
2. Analytics Service receives via REST API
3. Events stored in PostgreSQL
4. Metrics cached in Redis (1-hour TTL)
5. Dashboard endpoint aggregates data
6. Admin Panel displays real-time insights

## Security Architecture

### Authentication
- JWT tokens with 24-hour expiration
- Issued by User Service
- Verified on each request
- Refresh token mechanism (future)

### Authorization
- Role-based access control (RBAC)
- Roles: `user`, `admin`
- Enforced at service level
- Admin-only endpoints protected

### Network Security
- Services communicate within isolated network
- API Gateway is public-facing
- Internal network policies
- Database access restricted to services

### Data Protection
- Passwords hashed with bcrypt
- Sensitive data in environment variables
- SQL injection prevention via parameterized queries
- CSRF protection via CORS

## Scalability Considerations

### Horizontal Scaling
- Stateless microservices
- Load balancing via Nginx
- Database connection pooling
- Caching to reduce DB load

### Vertical Scaling
- Docker resource limits
- CPU and memory management
- Database indexes
- Query optimization

### Future Improvements
- Message queues (RabbitMQ/Kafka)
- Database sharding
- Microservice auto-scaling
- Distributed caching
- CDN for static assets

## High Availability

### Current Implementation
- Health checks on all services
- Docker restart policies
- Database persistence via volumes
- Docker Compose network bridging

### Production Enhancements
- Kubernetes for orchestration
- Multi-replica deployments
- Database clustering
- Load balancing
- Automated failover
- Distributed tracing

## Disaster Recovery

### Backup Strategy
- Database dumps daily
- Volume backups
- Configuration as code
- Git repository for source control

### Recovery Procedures
- Database restore from backups
- Service restart from images
- Infrastructure as Code (IaC)
- Documented runbooks

## Deployment Strategy

### Development
- `docker-compose.yml` with all services
- Hot reload enabled
- Verbose logging
- Development database

### Production
- `docker-compose.prod.yml` with production images
- Environment-specific configurations
- Secrets management
- Production database backups
- Monitoring and logging

## Performance Optimization

### Caching
- Redis for session and metrics caching
- HTTP caching headers
- Database query caching

### Database Optimization
- Indexes on frequently queried columns
- Connection pooling
- Query optimization
- Lazy loading

### Frontend Optimization
- Next.js static generation
- Code splitting
- Image optimization
- Gzip compression

## Monitoring and Observability

### Health Checks
- Service health endpoints
- Docker health checks
- Container orchestration

### Logging
- Centralized logging (future)
- Request/response logging
- Error tracking
- Application metrics

### Tracing
- Distributed tracing (future)
- Request correlation IDs
- Performance metrics

## API Versioning

- Current: `v1`
- Format: `/api/v1/endpoint`
- Backward compatibility maintained
- Breaking changes in new major version

## Technology Stack Summary

| Component | Technology | Version |
|-----------|-----------|---------|
| Admin Frontend | Angular | 17+ |
| Public Frontend | Next.js | 14+ |
| Product Service | FastAPI | 0.104+ |
| User Service | Express.js | 4.18+ |
| Analytics Service | FastAPI | 0.104+ |
| API Gateway | Nginx | 1.25+ |
| Container | Docker | 24+ |
| Orchestration | Docker Compose | 2.20+ |
| SQL Database | PostgreSQL | 16+ |
| NoSQL Database | MongoDB | 7+ |
| Cache | Redis | 7+ |

## Best Practices Implemented

1. **Containerization**: Docker best practices with multi-stage builds
2. **Configuration Management**: Environment variables and .env files
3. **Error Handling**: Comprehensive error responses
4. **Logging**: Structured logging across services
5. **Security**: Authentication, authorization, input validation
6. **Testing**: Health checks and service verification
7. **Documentation**: API docs, deployment guides, architecture docs
8. **Code Organization**: Clear separation of concerns
9. **Database Design**: Normalized schemas with proper indexes
10. **DevOps**: Infrastructure as Code with Docker Compose

## Future Enhancements

1. Kubernetes deployment
2. CI/CD pipeline (GitHub Actions)
3. Monitoring stack (Prometheus + Grafana)
4. Logging stack (ELK/Loki)
5. API Gateway with advanced features
6. GraphQL API
7. Message queue integration
8. Distributed transactions
9. Advanced caching strategies
10. Advanced monitoring and alerting
