# Microservices Product Catalogue Application

A complete cloud-native e-commerce product catalogue system built with microservices architecture, demonstrating modern DevOps practices.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│ API GATEWAY │
│ (Nginx) │
│ Port: 80/443 (HTTPS) │
└────────────┬─────────────────────────────┬──────────────┘
│ │
┌────────▼────────┐ ┌─────────▼───────┐
│ Admin Panel │ │ Public Website │
│ (Angular + │ │ (Next.js + │
│ Bootstrap) │ │ Tailwind CSS) │
│ Port: 4200 │ │ Port: 3000 │
└────────┬────────┘ └─────────┬───────┘
│ │
└────────────┬────────────────────────┘
│
┌────────────────┼────────────────────┐
│ │ │
┌────▼─────┐ ┌────▼─────┐ ┌─────▼──────┐
│ Product │ │ User │ │ Analytics │
│ Service │ │ Service │ │ Service │
│ (FastAPI)│ │ (Node.js)│ │ (FastAPI) │
│ Port:8001│ │ Port:8002│ │ Port:8003 │
└────┬─────┘ └────┬─────┘ └──────┬─────┘
│ │ │
▼ ▼ ▼
┌─────────────────────────────────────────────┐
│ Database Layer │
│ ┌──────────┐ ┌──────────┐ ┌───────────┐ │
│ │PostgreSQL│ │ MongoDB │ │ Redis │ │
│ │(Products)│ │ (Users) │ │ (Cache) │ │
│ └──────────┘ └──────────┘ └───────────┘ │
└─────────────────────────────────────────────┘
```

## Project Structure

```
microservices-product-catalogue/
├── frontend/
│   ├── admin-panel/              # Angular + Bootstrap
│   │   ├── src/
│   │   ├── Dockerfile
│   │   ├── angular.json
│   │   └── package.json
│   └── public-website/           # Next.js + Tailwind
│       ├── app/
│       ├── Dockerfile
│       ├── next.config.js
│       └── package.json
├── backend/
│   ├── product-service/          # FastAPI
│   │   ├── app/
│   │   ├── requirements.txt
│   │   ├── Dockerfile
│   │   └── main.py
│   ├── user-service/             # Node.js/Express
│   │   ├── src/
│   │   ├── package.json
│   │   ├── Dockerfile
│   │   └── server.js
│   └── analytics-service/        # FastAPI
│       ├── app/
│       ├── requirements.txt
│       ├── Dockerfile
│       └── main.py
├── gateway/
│   ├── nginx.conf
│   └── Dockerfile
├── docker-compose.yml
├── docker-compose.prod.yml
├── .env.example
├── .gitignore
└── README.md
```

## Technologies Used

### Frontend
- **Admin Panel**: Angular 17+, Bootstrap 5, RxJS
- **Public Website**: Next.js 14+, React 18, TailwindCSS

### Backend
- **Product Service**: FastAPI, Python 3.11+, PostgreSQL
- **User Service**: Node.js 20+, Express 4.18+, MongoDB
- **Analytics Service**: FastAPI, Python 3.11+, Redis + PostgreSQL

### Infrastructure
- **API Gateway**: Nginx
- **Containerization**: Docker & Docker Compose
- **Databases**: PostgreSQL, MongoDB, Redis

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 20+
- Python 3.11+
- Angular CLI (for local development)

### Running with Docker Compose

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd microservices-product-catalogue
   ```

2. **Create environment file**
   ```bash
   cp .env.example .env
   ```

3. **Start all services**
   ```bash
   docker-compose up -d
   ```

4. **Access applications**
   - Admin Panel: http://localhost:4200
   - Public Website: http://localhost:3000
   - API Gateway: http://localhost:80

5. **Check service health**
   ```bash
   docker-compose ps
   ```

6. **View logs**
   ```bash
   docker-compose logs -f [service-name]
   ```

### Stopping services
```bash
docker-compose down
```

### Removing all data (including volumes)
```bash
docker-compose down -v
```

## API Documentation

### Product Service (Port 8001)
- `GET /api/v1/products` - List all products
- `GET /api/v1/products/{id}` - Get product details
- `POST /api/v1/products` - Create product (Admin)
- `PUT /api/v1/products/{id}` - Update product (Admin)
- `DELETE /api/v1/products/{id}` - Delete product (Admin)
- `GET /api/v1/categories` - List categories
- `POST /api/v1/products/search` - Search products

API Documentation: http://localhost:8001/docs

### User Service (Port 8002)
- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/logout` - User logout
- `GET /api/v1/auth/me` - Get current user
- `PUT /api/v1/users/{id}` - Update user profile
- `GET /api/v1/users` - List users (Admin)

API Documentation: http://localhost:8002/docs

### Analytics Service (Port 8003)
- `POST /api/v1/analytics/track` - Track events
- `GET /api/v1/analytics/dashboard` - Dashboard stats
- `GET /api/v1/analytics/products` - Product insights
- `GET /api/v1/analytics/trends` - Trend analysis

API Documentation: http://localhost:8003/docs

## Environment Variables

See `.env.example` for all available configuration options:

Key variables:
- `POSTGRES_*` - PostgreSQL database credentials
- `MONGODB_*` - MongoDB database credentials
- `REDIS_*` - Redis cache credentials
- `JWT_SECRET` - JWT signing secret
- `ENVIRONMENT` - Development or production mode

## Local Development

### Product Service
```bash
cd backend/product-service
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

### User Service
```bash
cd backend/user-service
npm install
npm run dev  # or npm start for production
```

### Analytics Service
```bash
cd backend/analytics-service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8003
```

### Admin Panel
```bash
cd frontend/admin-panel
npm install
ng serve  # Runs on http://localhost:4200
```

### Public Website
```bash
cd frontend/public-website
npm install
npm run dev  # Runs on http://localhost:3000
```

## Docker Build & Push

### Build all images
```bash
docker-compose build
```

### Push to Docker Hub
```bash
# Tag images
docker tag microservices-product-catalogue-admin-panel yourusername/admin-panel:latest
docker tag microservices-product-catalogue-public-website yourusername/public-website:latest
docker tag microservices-product-catalogue-product-service yourusername/product-service:latest
docker tag microservices-product-catalogue-user-service yourusername/user-service:latest
docker tag microservices-product-catalogue-analytics-service yourusername/analytics-service:latest
docker tag microservices-product-catalogue-nginx-gateway yourusername/nginx-gateway:latest

# Push images
docker push yourusername/admin-panel:latest
docker push yourusername/public-website:latest
docker push yourusername/product-service:latest
docker push yourusername/user-service:latest
docker push yourusername/analytics-service:latest
docker push yourusername/nginx-gateway:latest
```

## Security Considerations

1. **Authentication**: JWT tokens with expiration
2. **Authorization**: Role-based access control (Admin/User)
3. **Data Validation**: Input sanitization on all endpoints
4. **CORS**: Properly configured cross-origin policies
5. **Environment Variables**: Never commit `.env` file
6. **HTTPS**: Enable SSL/TLS in production
7. **Rate Limiting**: API request throttling via Nginx
8. **SQL Injection Prevention**: Parameterized queries
9. **Password Security**: Bcrypt hashing

## Database Schemas

### Products (PostgreSQL)
```sql
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2),
    discount_percentage DECIMAL(5, 2),
    rating DECIMAL(3, 2),
    stock INTEGER,
    brand VARCHAR(100),
    category VARCHAR(100),
    thumbnail TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Users (MongoDB)
```javascript
{
    _id: ObjectId,
    email: string,
    password: string (hashed),
    firstName: string,
    lastName: string,
    role: "user" | "admin",
    createdAt: timestamp,
    updatedAt: timestamp
}
```

## Testing

Run integration tests:
```bash
docker-compose run --rm product-service pytest
docker-compose run --rm user-service npm test
docker-compose run --rm analytics-service pytest
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues and questions, please open an issue on GitHub or contact the development team.

## Deployment

### Production with Docker Compose
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Kubernetes Deployment
See `k8s/` directory for Kubernetes manifests.

### Monitoring
- Prometheus metrics available at `/metrics`
- Grafana dashboards included in the project
- Jaeger tracing for distributed tracing

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Angular Documentation](https://angular.io/)
- [Next.js Documentation](https://nextjs.org/)
- [Express.js Documentation](https://expressjs.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Nginx Documentation](https://nginx.org/)
