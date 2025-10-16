from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete

from db.session import get_session
from models.book import BookModel
from models.user import UserModel
from schemas.book_schema import BookCreate, BookResponse, BookCreationResponse
from api.v1.deps import get_current_user

router = APIRouter()

@router.post("/", response_model=BookCreationResponse)
async def create_book(book: BookCreate, session: AsyncSession = Depends(get_session), current_user: UserModel = Depends(get_current_user)):
    new_book = BookModel(**book.model_dump(), owner_id=current_user.id)
    session.add(new_book)
    await session.commit()
    await session.refresh(new_book)
    return {
        "message": "Book successfully added",
        "book_data": new_book
    }

@router.get("/", response_model=list[BookResponse])
async def get_books(session: AsyncSession = Depends(get_session), current_user: UserModel = Depends(get_current_user)):
    result = await session.execute(select(BookModel).filter(BookModel.owner_id == current_user.id))
    books = result.scalars().all()
    return books

@router.get("/{book_id}", response_model=BookResponse)
async def get_book(book_id: int, session: AsyncSession = Depends(get_session), current_user: UserModel = Depends(get_current_user)):
    book = await session.get(BookModel, book_id)
    if not book or book.owner_id != current_user.id:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.delete("/{book_id}")
async def delete_book(book_id: int, session: AsyncSession = Depends(get_session), current_user: UserModel = Depends(get_current_user)):
    book = await session.get(BookModel, book_id)
    if not book or book.owner_id != current_user.id:
        raise HTTPException(status_code=404, detail="Book not found")
    
    await session.execute(delete(BookModel).where(BookModel.id == book_id))
    await session.commit()
    return {"message": "Book successfully deleted"}