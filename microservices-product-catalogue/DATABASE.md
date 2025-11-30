# Database Initialization Scripts

This directory contains database initialization scripts for the microservices application.

## PostgreSQL Initialization

### For Product Service

```sql
-- Create product_db if not exists
CREATE DATABASE product_db;

-- Connect to product_db
\c product_db

-- Create products table
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    discount_percentage DECIMAL(5, 2) DEFAULT 0,
    rating DECIMAL(3, 2) DEFAULT 0,
    stock INTEGER DEFAULT 0,
    brand VARCHAR(100),
    category VARCHAR(100),
    thumbnail VARCHAR(500),
    images TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes
CREATE INDEX idx_category ON products(category);
CREATE INDEX idx_brand ON products(brand);
CREATE INDEX idx_price ON products(price);
CREATE INDEX idx_created_at ON products(created_at);

-- Enable text search
CREATE INDEX idx_title_search ON products USING GIN(
    to_tsvector('english', title)
);
CREATE INDEX idx_description_search ON products USING GIN(
    to_tsvector('english', description)
);
```

### For Analytics Service

```sql
-- Create analytics_db if not exists
CREATE DATABASE analytics_db;

-- Connect to analytics_db
\c analytics_db

-- Create events table
CREATE TABLE events (
    id SERIAL PRIMARY KEY,
    event_type VARCHAR(50) NOT NULL,
    product_id INTEGER,
    user_id VARCHAR(255),
    metadata TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes
CREATE INDEX idx_event_type ON events(event_type);
CREATE INDEX idx_product_id ON events(product_id);
CREATE INDEX idx_user_id ON events(user_id);
CREATE INDEX idx_timestamp ON events(timestamp);

-- Create product_metrics table
CREATE TABLE product_metrics (
    id SERIAL PRIMARY KEY,
    product_id INTEGER UNIQUE,
    total_views INTEGER DEFAULT 0,
    total_purchases INTEGER DEFAULT 0,
    total_revenue DECIMAL(12, 2) DEFAULT 0,
    average_rating DECIMAL(3, 2) DEFAULT 0,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes
CREATE INDEX idx_product_id_metrics ON product_metrics(product_id);
```

## MongoDB Initialization

### For User Service

```javascript
// Connect to users_db
use users_db;

// Create users collection with validation
db.createCollection("users", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["email", "password", "firstName", "lastName"],
      properties: {
        _id: { bsonType: "objectId" },
        email: {
          bsonType: "string",
          pattern: "^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$"
        },
        password: { bsonType: "string" },
        firstName: { bsonType: "string" },
        lastName: { bsonType: "string" },
        role: {
          bsonType: "string",
          enum: ["user", "admin"],
          default: "user"
        },
        createdAt: { bsonType: "date" },
        updatedAt: { bsonType: "date" }
      }
    }
  }
});

// Create indexes
db.users.createIndex({ email: 1 }, { unique: true });
db.users.createIndex({ createdAt: 1 });
db.users.createIndex({ role: 1 });

// Create admin user
db.users.insertOne({
  email: "admin@example.com",
  password: "$2a$10$...", // bcrypt hashed password
  firstName: "Admin",
  lastName: "User",
  role: "admin",
  createdAt: new Date(),
  updatedAt: new Date()
});
```

## Redis Initialization

### Cache Schema

No schema required for Redis, but following key naming conventions:

```
analytics:dashboard:metrics -> Cached dashboard stats
analytics:product:{id}:insights -> Cached product metrics
session:{token} -> User session data
rate_limit:{ip} -> Rate limiting counter
```

## Automatic Initialization

Services automatically create tables on startup. Manual initialization is only needed if you want to pre-populate data.

## Backup and Restore

### PostgreSQL Backup

```bash
docker exec postgres pg_dump -U postgres product_db > product_db_backup.sql
docker exec postgres pg_dump -U postgres analytics_db > analytics_db_backup.sql
```

### PostgreSQL Restore

```bash
docker exec -i postgres psql -U postgres < product_db_backup.sql
docker exec -i postgres psql -U postgres < analytics_db_backup.sql
```

### MongoDB Backup

```bash
docker exec mongodb mongodump --username admin --password mongo_password --out /backup
```

### MongoDB Restore

```bash
docker exec -i mongodb mongorestore --username admin --password mongo_password /backup
```

## Troubleshooting

### Reset All Databases

```bash
# PostgreSQL
docker exec postgres psql -U postgres -c "DROP DATABASE IF EXISTS product_db, analytics_db;"

# MongoDB
docker exec mongodb mongosh --username admin --password mongo_password --eval "use users_db; db.users.deleteMany({}); db.users.drop();"

# Then restart services
docker-compose restart
```
