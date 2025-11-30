from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, field_validator
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
import httpx
import os
from datetime import datetime
import logging

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Environment variables
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres_password@postgres:5432/product_db"
)
DUMMY_JSON_API = os.getenv("DUMMY_JSON_API_URL", "https://dummyjson.com")

# Database setup
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# FastAPI app
app = FastAPI(
    title="Product Service",
    description="Microservices Product Catalogue - Product Service",
    version="1.0.0",
    docs_url="/api/v1/docs",
    openapi_url="/api/v1/openapi.json"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database Models
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    price = Column(Float)
    discount_percentage = Column(Float, default=0)
    rating = Column(Float, default=0)
    stock = Column(Integer, default=0)
    brand = Column(String(100))
    category = Column(String(100))
    thumbnail = Column(String(500))
    images = Column(Text)  # JSON stringified
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic Models
class ProductBase(BaseModel):
    title: str
    description: str | None = None
    price: float
    discount_percentage: float = 0
    rating: float = 0
    stock: int = 0
    brand: str | None = None
    category: str
    thumbnail: str | None = None
    images: list[str] | None = None

    @field_validator("images", mode="before")
    @classmethod
    def _parse_images(cls, v):
        if v is None:
            return None
        if isinstance(v, str):
            s = v.strip()
            if s == "":
                return []
            return [item for item in s.split(",") if item]
        return v


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    price: float | None = None
    discount_percentage: float | None = None
    rating: float | None = None
    stock: int | None = None
    brand: str | None = None
    category: str | None = None
    thumbnail: str | None = None
    images: list[str] | None = None


class ProductResponse(ProductBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class CategoryResponse(BaseModel):
    name: str
    count: int


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Health Check
@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy", "service": "product-service"}


# Routes
@app.get("/api/v1/products", response_model=list[ProductResponse], tags=["Products"])
async def list_products(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    category: str | None = Query(None),
    db: Session = Depends(get_db)
):
    """List all products with pagination and optional category filter"""
    query = db.query(Product)
    
    if category:
        query = query.filter(Product.category == category)
    
    total = query.count()
    products = query.offset(skip).limit(limit).all()
    
    return products


@app.get("/api/v1/products/{product_id}", response_model=ProductResponse, tags=["Products"])
async def get_product(product_id: int, db: Session = Depends(get_db)):
    """Get a specific product by ID"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.post("/api/v1/products", response_model=ProductResponse, tags=["Products"])
async def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    """Create a new product (Admin only)"""
    images_str = ",".join(product.images) if product.images else ""
    db_product = Product(
        title=product.title,
        description=product.description,
        price=product.price,
        discount_percentage=product.discount_percentage,
        rating=product.rating,
        stock=product.stock,
        brand=product.brand,
        category=product.category,
        thumbnail=product.thumbnail,
        images=images_str
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    response = {
        "id": db_product.id,
        "title": db_product.title,
        "description": db_product.description,
        "price": db_product.price,
        "discount_percentage": db_product.discount_percentage,
        "rating": db_product.rating,
        "stock": db_product.stock,
        "brand": db_product.brand,
        "category": db_product.category,
        "thumbnail": db_product.thumbnail,
        "images": [] if not db_product.images else [i for i in db_product.images.split(",") if i],
        "created_at": db_product.created_at.isoformat(),
        "updated_at": db_product.updated_at.isoformat(),
    }
    return JSONResponse(content=response, status_code=201)


@app.put("/api/v1/products/{product_id}", response_model=ProductResponse, tags=["Products"])
async def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    """Update a product (Admin only)"""
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    update_data = product.dict(exclude_unset=True)
    if "images" in update_data:
        update_data["images"] = ",".join(update_data["images"]) if update_data["images"] else ""
    
    for field, value in update_data.items():
        setattr(db_product, field, value)
    
    db_product.updated_at = datetime.utcnow()
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


@app.delete("/api/v1/products/{product_id}", tags=["Products"])
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Delete a product (Admin only)"""
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted successfully"}


@app.get("/api/v1/categories", response_model=list[CategoryResponse], tags=["Categories"])
async def list_categories(db: Session = Depends(get_db)):
    """List all product categories"""
    from sqlalchemy import func
    categories = db.query(
        Product.category,
        func.count(Product.id).label("count")
    ).group_by(Product.category).all()
    
    return [
        CategoryResponse(name=cat[0], count=cat[1])
        for cat in categories if cat[0]
    ]


@app.post("/api/v1/products/search", response_model=list[ProductResponse], tags=["Products"])
async def search_products(
    query: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):
    """Search products by title or description"""
    search_term = f"%{query}%"
    products = db.query(Product).filter(
        (Product.title.ilike(search_term)) |
        (Product.description.ilike(search_term))
    ).all()
    return products


@app.post("/api/v1/products/seed", tags=["Admin"])
async def seed_products(db: Session = Depends(get_db)):
    """Seed products from DummyJSON API"""
    # Check if products already exist
    if db.query(Product).first():
        raise HTTPException(status_code=400, detail="Products already seeded")
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{DUMMY_JSON_API}/products?limit=100")
            response.raise_for_status()
            data = response.json()
            
            products = data.get("products", [])
            
            for product_data in products:
                images_str = ",".join(product_data.get("images", []))
                db_product = Product(
                    title=product_data.get("title"),
                    description=product_data.get("description"),
                    price=product_data.get("price"),
                    discount_percentage=product_data.get("discountPercentage", 0),
                    rating=product_data.get("rating", 0),
                    stock=product_data.get("stock", 0),
                    brand=product_data.get("brand"),
                    category=product_data.get("category"),
                    thumbnail=product_data.get("thumbnail"),
                    images=images_str
                )
                db.add(db_product)
            
            db.commit()
            return {
                "message": f"Successfully seeded {len(products)} products",
                "count": len(products)
            }
    except Exception as e:
        logger.error(f"Error seeding products: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error seeding products: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
