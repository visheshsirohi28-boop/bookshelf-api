# Bookshelf API

A simple REST API built with FastAPI to manage a reading list.

## How to install
pip install -r requirements.txt

## How to run
uvicorn main:app --reload

## Endpoints
- GET    /books           → get all books
- POST   /books           → add a book
- GET    /books/{id}      → get one book
- PUT    /books/{id}      → update a rating
- DELETE /books/{id}      → delete a book
