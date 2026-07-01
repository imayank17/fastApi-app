from fastapi import FastAPI  # type: ignore[import]
from app.database import Base, engine
from app.routes.book import router as book_router
from app.models.book import Book

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(
    title="Book Management API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Book Management API"
    }

app.include_router(book_router)
