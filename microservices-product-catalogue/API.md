# API Documentation

## Base URL

- Development: `http://localhost`
- Production: `https://yourdomain.com`

## Authentication

Most endpoints require JWT token in header:

```bash
Authorization: Bearer <token>
```

## Product Service

Base URL: `/api/v1/products` (routes to port 8001)

### Get All Products

```bash
GET /api/v1/products?skip=0&limit=10&category=electronics
```

**Query Parameters:**
- `skip`: Number of products to skip (default: 0)
- `limit`: Number of products to return (default: 10, max: 100)
- `category`: Filter by category (optional)

**Response:**
```json
[
  {
    "id": 1,
    "title": "Product Name",
    "description": "Description",
    "price": 99.99,
    "discount_percentage": 10.5,
    "rating": 4.5,
    "stock": 100,
    "brand": "Brand Name",
    "category": "electronics",
    "thumbnail": "https://...",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

### Get Product by ID

```bash
GET /api/v1/products/{id}
```

### Create Product (Admin Only)

```bash
POST /api/v1/products
Content-Type: application/json
Authorization: Bearer <token>

{
  "title": "New Product",
  "description": "Description",
  "price": 99.99,
  "discount_percentage": 10.5,
  "category": "electronics",
  "brand": "Brand",
  "stock": 100,
  "thumbnail": "https://..."
}
```

### Update Product (Admin Only)

```bash
PUT /api/v1/products/{id}
Content-Type: application/json
Authorization: Bearer <token>

{
  "price": 89.99,
  "stock": 95
}
```

### Delete Product (Admin Only)

```bash
DELETE /api/v1/products/{id}
Authorization: Bearer <token>
```

### Get Categories

```bash
GET /api/v1/categories
```

**Response:**
```json
[
  {
    "name": "electronics",
    "count": 25
  },
  {
    "name": "clothing",
    "count": 18
  }
]
```

### Search Products

```bash
POST /api/v1/products/search?query=laptop
```

### Seed Products (Admin Only)

```bash
POST /api/v1/products/seed
Authorization: Bearer <token>
```

Imports 100 products from DummyJSON API.

## User Service

Base URL: `/api/v1/auth` or `/api/v1/users` (routes to port 8002)

### Register

```bash
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword",
  "firstName": "John",
  "lastName": "Doe"
}
```

**Response:**
```json
{
  "message": "User registered successfully",
  "token": "eyJhbGc...",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "firstName": "John",
    "lastName": "Doe",
    "role": "user"
  }
}
```

### Login

```bash
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}
```

### Get Current User

```bash
GET /api/v1/auth/me
Authorization: Bearer <token>
```

### Logout

```bash
POST /api/v1/auth/logout
Authorization: Bearer <token>
```

### Update User Profile

```bash
PUT /api/v1/users/{id}
Authorization: Bearer <token>
Content-Type: application/json

{
  "firstName": "Jane",
  "lastName": "Smith",
  "email": "newemail@example.com"
}
```

### List Users (Admin Only)

```bash
GET /api/v1/users
Authorization: Bearer <token>
```

## Analytics Service

Base URL: `/api/v1/analytics` (routes to port 8003)

### Track Event

```bash
POST /api/v1/analytics/track
Content-Type: application/json

{
  "event_type": "view",
  "product_id": 1,
  "user_id": "user123",
  "metadata": {
    "page": "products",
    "duration": 30
  }
}
```

**Event Types:**
- `view`: Product view
- `purchase`: Purchase event
- `review`: Product review
- `cart_add`: Added to cart

### Get Dashboard Stats

```bash
GET /api/v1/analytics/dashboard
```

**Response:**
```json
{
  "total_events": 1000,
  "total_views": 800,
  "total_purchases": 200,
  "total_revenue": 15000.50,
  "top_products": [
    {
      "product_id": 1,
      "events": 120
    }
  ],
  "recent_events": [
    {
      "id": 1,
      "event_type": "purchase",
      "product_id": 1,
      "timestamp": "2024-01-01T12:00:00"
    }
  ]
}
```

### Get Product Insights

```bash
GET /api/v1/analytics/products/{product_id}
```

**Response:**
```json
{
  "product_id": 1,
  "total_views": 150,
  "total_purchases": 45,
  "total_revenue": 3500.00,
  "average_rating": 4.5
}
```

### Get Trends

```bash
GET /api/v1/analytics/trends?days=7
```

**Query Parameters:**
- `days`: Number of days to retrieve (default: 7, max: 90)

**Response:**
```json
[
  {
    "date": "2024-01-01",
    "views": 100,
    "purchases": 20,
    "revenue": 1500.00
  },
  {
    "date": "2024-01-02",
    "views": 120,
    "purchases": 25,
    "revenue": 1800.00
  }
]
```

## Error Responses

All errors follow standard HTTP status codes:

```json
{
  "error": "Error message",
  "detail": "Additional details"
}
```

**Common Status Codes:**
- `200`: Success
- `201`: Created
- `400`: Bad Request
- `401`: Unauthorized
- `403`: Forbidden
- `404`: Not Found
- `500`: Server Error

## Rate Limiting

API Gateway implements rate limiting:
- General endpoints: 30 requests/second
- API endpoints: 10 requests/second
- Burst: Up to 50 requests allowed

## CORS

All endpoints support CORS. Allowed origins: `*` (development)

## Pagination

Endpoints supporting pagination use:
- `skip`: Number of items to skip
- `limit`: Number of items to return (max: 100)

## API Testing

### Using cURL

```bash
# Get all products
curl http://localhost/api/v1/products

# Create product with token
curl -X POST http://localhost/api/v1/products \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Product","price":99.99,...}'
```

### Using Postman

1. Import endpoints from API documentation
2. Set up Bearer token authentication
3. Create environment variables for base URL
4. Test individual endpoints

### Using Python

```python
import requests

# Get products
response = requests.get('http://localhost/api/v1/products')
print(response.json())

# Create product
headers = {'Authorization': f'Bearer {token}'}
data = {'title': 'Product', 'price': 99.99}
response = requests.post(
    'http://localhost/api/v1/products',
    json=data,
    headers=headers
)
```

## WebSocket Support

Not currently implemented. Planned for v2.0.

## Versioning

API version is indicated in URL: `/api/v1/`

Future versions will use `/api/v2/`, etc.
