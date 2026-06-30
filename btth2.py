from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Đắc Nhân Tâm",
        "author": "Dale Carnegie",
        "category": "Self-help",
        "year": 1936,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Nhà Giả Kim",
        "author": "Paulo Coelho",
        "category": "Fiction",
        "year": 1988,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Tuổi Trẻ Đáng Giá Bao Nhiêu?",
        "author": "Rosie Nguyễn",
        "category": "Self-help",
        "year": 2016,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Cây Cam Ngọt Của Tôi",
        "author": "José Mauro de Vasconcelos",
        "category": "Novel",
        "year": 1968,
        "is_available": True
    }
]

@app.get("/books/statistics")
def book_statistics():
    available_books = 0
    borrowed_books = 0
    total_books = len(books)
    
    for book in books:
        if book["is_available"]:
            available_books += 1
        else:
            borrowed_books += 1
            
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_categories():
    unique_categories = set()
    for book in books:
        unique_categories.add(book["category"])
        
    return {
        "categories": list(unique_categories)
    }

@app.get("/books/latest")
def get_latest_book():
    if not books:
        return {"message": "No books available"}
        
    latest_book = max(books, key=lambda book: book["year"])
    return latest_book

@app.get("/books/available")
def get_available_books():
    result = []
    for book in books:
        if book["is_available"] == True:
            result.append(book)
    return result

@app.get("/books/borrowed")
def get_borrowed_books():
    return [book for book in books if book["is_available"] == False]