from fastapi import FastAPI, HTTPException
app = FastAPI()
books = []
counter = 1
@app.get("/books")
def get_books():
     return books
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] ==   book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")
@app.post("/books")
def add_book(book: dict):
    global counter
    new_book = {
        "id": counter,
        "title": book.get("title"),
        "author": book.get("author"),
        "year": book.get("year")
 }
    books.append(new_book)
    counter += 1
    return new_book
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted"}
    raise HTTPException(status_code=404, detail="Book not found")books = [
    {"id": 1, "title": "the end", "author": "Ofir Machluf", "year":2003},
    {"id": 2, "title": "all songs", "author": "Omer Adam","year":2020},
    {"id": 3, "title": "next dor", "author": "Dor Machluf","year":2000}
]