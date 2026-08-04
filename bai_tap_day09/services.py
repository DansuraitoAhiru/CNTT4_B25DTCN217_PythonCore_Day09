from sqlalchemy.orm import Session
from models import BookModel
from schemas import BookUpdate
from fastapi import HTTPException

def update_book(db: Session, book_id: int, book_in: BookUpdate):
    try:
        book = db.query(BookModel).filter(BookModel.id == book_id).first()
        if not book:
            return None
        for key, value in book_in.model_dump().items():
            setattr(book, key, value)
        db.commit()
        db.refresh(book)
        return book
    except HTTPException:
        db.rollback()
        raise
    except Exception as error:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(error))

def delete_book(db: Session, book_id: int):
    try:
        book = db.query(BookModel).filter(BookModel.id == book_id).first()
        if not book:
            return None
        db.delete(book)
        db.commit()
        return book
    except HTTPException:
        db.rollback()
        raise
    except Exception as error:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(error))