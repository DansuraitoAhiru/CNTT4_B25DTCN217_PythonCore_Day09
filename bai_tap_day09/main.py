from fastapi import FastAPI, HTTPException, status, Depends
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from schemas import BookUpdate, BookResponse
from services import update_book as update_service, delete_book as delete_service

Base.metadata.create_all(engine)
app = FastAPI()

@app.put("/books/{id}", response_model=BookResponse)
def update_book(book_id: int, book_in: BookUpdate, db: Session = Depends(get_db)):
    book = update_service(db, book_id, book_in)
    if not book:
        raise HTTPException(status_code=404, detail="Sách không tồn tại trong hệ thống")
    return book

@app.delete("/books/{id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    deleted_book = delete_service(db, book_id)
    if not deleted_book:
        raise HTTPException(status_code=404, detail="Sách không tồn tại trong hệ thống")
    return {"message": f"Đã xóa thành công sách ID {book_id}"}