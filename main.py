from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Book(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


@app.post("/books", status_code=201, response_model=Book)
async def create_book(book: Book):
    return book


@app.get("/books")
async def get_books():
    return []


@app.get("/books/{book_id}")
async def get_book(book_id: int):
    return {"book_id": book_id}
