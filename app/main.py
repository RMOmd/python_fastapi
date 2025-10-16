import uvicorn
from fastapi import FastAPI

from api.v1.routers import books, auth
from db.session import engine
from models.book import Base as BookBase
from models.user import Base as UserBase

app = FastAPI()

app.include_router(books.router, prefix="/books", tags=["books"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])

@app.post("/setup_database")
async def setup_database():
    async with engine.begin() as conn:
        await conn.run_sync(BookBase.metadata.drop_all)
        await conn.run_sync(UserBase.metadata.drop_all)
        await conn.run_sync(BookBase.metadata.create_all)
        await conn.run_sync(UserBase.metadata.create_all)
    return {"message": "Database setup complete"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)