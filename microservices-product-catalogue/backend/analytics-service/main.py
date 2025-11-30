from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, timedelta
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
import redis
import json
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Environment variables
POSTGRES_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres_password@postgres:5432/analytics_db"
)
REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD", "redis_password")

# Database setup
engine = create_engine(POSTGRES_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Redis setup
redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    password=REDIS_PASSWORD,
    decode_responses=True
)

# FastAPI app
app = FastAPI(
    title="Analytics Service",
    description="Microservices Product Catalogue - Analytics Service",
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
class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String(50), nullable=False)  # view, purchase, review, etc.
    product_id = Column(Integer)
    user_id = Column(String)
    event_metadata = Column(String)  # JSON stringified
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)


class ProductMetric(Base):
    __tablename__ = "product_metrics"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, unique=True, index=True)
    total_views = Column(Integer, default=0)
    total_purchases = Column(Integer, default=0)
    total_revenue = Column(Float, default=0)
    average_rating = Column(Float, default=0)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic Models
class EventData(BaseModel):
    event_type: str
    product_id: int | None = None
    user_id: str | None = None
    event_metadata: dict | None = None


class TrackResponse(BaseModel):
    message: str
    event_id: int | None = None


class DashboardStats(BaseModel):
    total_events: int
    total_views: int
    total_purchases: int
    total_revenue: float
    top_products: list[dict]
    recent_events: list[dict]


class ProductInsight(BaseModel):
    product_id: int
    total_views: int
    total_purchases: int
    total_revenue: float
    average_rating: float


class TrendData(BaseModel):
    date: str
    views: int
    purchases: int
    revenue: float


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Cache helpers
def get_cache_key(key: str) -> str | None:
    try:
        return redis_client.get(key)
    except Exception as e:
        logger.error(f"Redis error: {e}")
        return None


def set_cache(key: str, value: str, ttl: int = 3600):
    try:
        redis_client.setex(key, ttl, value)
    except Exception as e:
        logger.error(f"Redis error: {e}")


# Health Check
@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy", "service": "analytics-service"}


# Analytics Routes
@app.post("/api/v1/analytics/track", response_model=TrackResponse, tags=["Analytics"])
async def track_event(event: EventData, db: Session = Depends(get_db)):
    """Track an event"""
    try:
        metadata_str = json.dumps(event.event_metadata) if event.event_metadata else None
        
        db_event = Event(
            event_type=event.event_type,
            product_id=event.product_id,
            user_id=event.user_id,
            event_metadata=metadata_str,
            timestamp=datetime.utcnow()
        )
        
        db.add(db_event)
        db.commit()
        db.refresh(db_event)
        
        # Invalidate cache
        redis_client.delete("dashboard_stats")
        
        return TrackResponse(message="Event tracked successfully", event_id=db_event.id)
    except Exception as e:
        logger.error(f"Error tracking event: {e}")
        raise HTTPException(status_code=500, detail="Error tracking event")


@app.get("/api/v1/analytics/dashboard", response_model=DashboardStats, tags=["Analytics"])
async def get_dashboard_stats(db: Session = Depends(get_db)):
    """Get dashboard statistics"""
    # Try cache first
    cache_key = "dashboard_stats"
    cached_data = get_cache_key(cache_key)
    if cached_data:
        return DashboardStats(**json.loads(cached_data))
    
    try:
        # Total events
        total_events = db.query(Event).count()
        
        # Events by type
        total_views = db.query(Event).filter(Event.event_type == "view").count()
        total_purchases = db.query(Event).filter(Event.event_type == "purchase").count()
        
        # Total revenue from purchase events
        purchase_events = db.query(Event).filter(Event.event_type == "purchase").all()
        total_revenue = 0
        for event in purchase_events:
            if event.event_metadata:
                try:
                    metadata = json.loads(event.event_metadata)
                    total_revenue += metadata.get("price", 0)
                except:
                    pass
        
        # Top products
        top_products_query = db.query(
            Event.product_id,
            func.count(Event.id).label("count")
        ).filter(Event.product_id.isnot(None)).group_by(Event.product_id).order_by(
            func.count(Event.id).desc()
        ).limit(5).all()
        
        top_products = [
            {"product_id": product_id, "events": count}
            for product_id, count in top_products_query
        ]
        
        # Recent events
        recent_events_data = db.query(Event).order_by(
            Event.timestamp.desc()
        ).limit(10).all()
        
        recent_events = [
            {
                "id": event.id,
                "event_type": event.event_type,
                "product_id": event.product_id,
                "timestamp": event.timestamp.isoformat()
            }
            for event in recent_events_data
        ]
        
        stats = DashboardStats(
            total_events=total_events,
            total_views=total_views,
            total_purchases=total_purchases,
            total_revenue=total_revenue,
            top_products=top_products,
            recent_events=recent_events
        )
        
        # Cache result
        set_cache(cache_key, stats.json())
        
        return stats
    except Exception as e:
        logger.error(f"Error getting dashboard stats: {e}")
        raise HTTPException(status_code=500, detail="Error getting dashboard stats")



@app.get("/api/v1/analytics/products", response_model=list[ProductInsight], tags=["Analytics"])
async def get_all_product_insights(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get insights for all products"""
    try:
        # Get all unique product IDs from events
        product_ids = db.query(Event.product_id).filter(
            Event.product_id.isnot(None)
        ).distinct().offset(skip).limit(limit).all()
        
        insights = []
        for (pid,) in product_ids:
            # Reuse logic for single product insight
            # In a real app, this should be optimized with a single aggregation query
            views = db.query(Event).filter(
                Event.product_id == pid,
                Event.event_type == "view"
            ).count()
            
            purchases = db.query(Event).filter(
                Event.product_id == pid,
                Event.event_type == "purchase"
            ).count()
            
            purchase_events = db.query(Event).filter(
                Event.product_id == pid,
                Event.event_type == "purchase"
            ).all()
            
            revenue = 0
            for event in purchase_events:
                if event.event_metadata:
                    try:
                        metadata = json.loads(event.event_metadata)
                        revenue += metadata.get("price", 0)
                    except:
                        pass
            
            review_events = db.query(Event).filter(
                Event.product_id == pid,
                Event.event_type == "review"
            ).all()
            
            avg_rating = 0
            if review_events:
                ratings = []
                for event in review_events:
                    if event.event_metadata:
                        try:
                            metadata = json.loads(event.event_metadata)
                            if "rating" in metadata:
                                ratings.append(metadata["rating"])
                        except:
                            pass
                avg_rating = sum(ratings) / len(ratings) if ratings else 0
            
            insights.append(ProductInsight(
                product_id=pid,
                total_views=views,
                total_purchases=purchases,
                total_revenue=revenue,
                average_rating=avg_rating
            ))
            
        return insights
    except Exception as e:
        logger.error(f"Error getting all product insights: {e}")
        raise HTTPException(status_code=500, detail="Error getting all product insights")


@app.get("/api/v1/analytics/products/{product_id}", response_model=ProductInsight, tags=["Analytics"])
async def get_product_insights(product_id: int, db: Session = Depends(get_db)):
    """Get insights for a specific product"""
    try:
        views = db.query(Event).filter(
            Event.product_id == product_id,
            Event.event_type == "view"
        ).count()
        
        purchases = db.query(Event).filter(
            Event.product_id == product_id,
            Event.event_type == "purchase"
        ).count()
        
        # Calculate revenue
        purchase_events = db.query(Event).filter(
            Event.product_id == product_id,
            Event.event_type == "purchase"
        ).all()
        
        revenue = 0
        for event in purchase_events:
            if event.event_metadata:
                try:
                    metadata = json.loads(event.event_metadata)
                    revenue += metadata.get("price", 0)
                except:
                    pass
        
        # Get average rating from reviews
        review_events = db.query(Event).filter(
            Event.product_id == product_id,
            Event.event_type == "review"
        ).all()
        
        avg_rating = 0
        if review_events:
            ratings = []
            for event in review_events:
                if event.event_metadata:
                    try:
                        metadata = json.loads(event.event_metadata)
                        if "rating" in metadata:
                            ratings.append(metadata["rating"])
                    except:
                        pass
            avg_rating = sum(ratings) / len(ratings) if ratings else 0
        
        return ProductInsight(
            product_id=product_id,
            total_views=views,
            total_purchases=purchases,
            total_revenue=revenue,
            average_rating=avg_rating
        )
    except Exception as e:
        logger.error(f"Error getting product insights: {e}")
        raise HTTPException(status_code=500, detail="Error getting product insights")


@app.get("/api/v1/analytics/trends", response_model=list[TrendData], tags=["Analytics"])
async def get_trends(days: int = Query(7, ge=1, le=90), db: Session = Depends(get_db)):
    """Get trend data for the last N days"""
    try:
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=days)
        
        trends = []
        
        for i in range(days):
            current_date = start_date + timedelta(days=i)
            next_date = current_date + timedelta(days=1)
            
            day_events = db.query(Event).filter(
                Event.timestamp >= current_date,
                Event.timestamp < next_date
            ).all()
            
            views = len([e for e in day_events if e.event_type == "view"])
            purchases = len([e for e in day_events if e.event_type == "purchase"])
            
            revenue = 0
            for event in day_events:
                if event.event_type == "purchase" and event.event_metadata:
                    try:
                        metadata = json.loads(event.event_metadata)
                        revenue += metadata.get("price", 0)
                    except:
                        pass
            
            trends.append(TrendData(
                date=current_date.date().isoformat(),
                views=views,
                purchases=purchases,
                revenue=revenue
            ))
        
        return trends
    except Exception as e:
        logger.error(f"Error getting trends: {e}")
        raise HTTPException(status_code=500, detail="Error getting trends")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
