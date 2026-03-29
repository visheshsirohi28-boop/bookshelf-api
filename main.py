from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI() #creates a api app you want

books = {} #database,python dictionary
next_id=1 #unique id of books

class Book(BaseModel):
    title:str
    author:str
    rating:int

class Updaterating(BaseModel):
    rating:int #this class tells that only the rating can be updated in in

#1.adding a book
@app.post("/books")
def add_book(book:Book):
    global next_id
    book_data={"id":next_id,**book.dict()}
    books[next_id]=book_data
    next_id += 1
    return book_data

#2.getting all books    
@app.get("/books")
def get_all_books():
    return list(books.values())

#3.getting a book by it's id 
@app.get("/books/{book_id}")
def get_book(book_id:int):
    if book_id not in books:
        raise HTTPException(status_code=404,detail="Book not found")
    return books[book_id]

#4.updating an book rating using PUT
@app.put("/books/{book_id}")
def update_rating(book_id:int,update:Updaterating):
    if book_id not in books:
        raise HTTPException(status_code=404,detail="Book not found")
    books[book_id]["rating"] = update.rating
    return books[book_id]

#5.deleting a book
@app.delete("/books/{book_id}")
def delete_book(book_id:int):
    if book_id not in books:
        raise HTTPException(status_code=404,deatil="Book not found")
    deleted= books.pop(book_id)
    return{"message": "Book Deleted","book":deleted}