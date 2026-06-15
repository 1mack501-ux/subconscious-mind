from fastapi import FastAPI
from app.routers import uploads

app = FastAPI(title="The Subconscious Mind API")

@app.get("/")
async def root():
    return {"message": "Welcome to The Subconscious Mind API"}

# Include routers
app.include_router(uploads.router, prefix="/v1/uploads", tags=["uploads"])
