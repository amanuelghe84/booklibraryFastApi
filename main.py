

from datetime import datetime
from enum import Enum

import os
from typing import TypedDict

import uvicorn
from fastapi import FastAPI, status, BackgroundTasks


class BookType(TypedDict):
    id: int
    title: str
    author: str
    published: str
    pages: int
    in_stock: bool
    price: float
    rating: float


class PartialBookType(TypedDict):
    id: int | None
    title: str | None
    author: str | None
    published: str | None
    pages: int | None
    in_stock: bool | None
    price: float | None
    rating: float | None


class BookOpResponse(TypedDict):
    success: bool
    message: str
    
    
class UserType(TypedDict):
    id: int
    username: str
    email: str
    full_name: str | None
    disabled: bool | None
    

class Actions(str, Enum):
    CREATE = "create" 
    UPDATE = "update"
    DELETE = "delete"
    
class ActivityType(TypedDict):
    id: int
    user_id: int
    book_id: int
    action: Actions
    timestamp: datetime



# Sample data
books: list[BookType] = [
    {
        "id": 1,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "published": "2008-08-01",
        "pages": 464,
        "in_stock": True,
        "price": 35.99,
        "rating": 4.7,
    }
]

users: list[UserType] = [
    {
        "id": 1,
        "username": "johndoe",
        "email": "johndoe@example.com",
        "full_name": "John Doe",
        "disabled": False,
    },
    {
        "id": 2,
        "username": "janedoe",
        "email": "janedoe@example.com",
        "full_name": "Jane Doe",
        "disabled": False,
    }
]


# activities
activities: list[ActivityType] = []


# Environment configuration
APP_NAME = os.getenv("APP_NAME", "Books Catalog API")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_DESCRIPTION = os.getenv("APP_DESCRIPTION", "A simple API to manage a books catalog")
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8000"))
RELOAD = os.getenv("RELOAD", "True").lower() == "true"


# Create FastApi app
app = FastAPI(title=APP_NAME, description=APP_DESCRIPTION, version=APP_VERSION)

# class Actions(str, Enum):
#     CREATE = "create" 
#     UPDATE = "update"
#     DELETE = "delete"
    
# class ActivityType(TypedDict):
#     id: int
#     user_id: int
#     book_id: int
#     action: Actions
#     timestamp: datetime

# background task
def register_activity(book_id: int, user_id:int, action: str) -> None:
    activities.append(ActivityType(
        id=len(activities) + 1,
        book_id=book_id,
        user_id=user_id,
        action= action,
        timestamp=datetime.now()
    ))

""" 
request => [server] => [create_book]
 request will be blocked until all the code within create_book is executed
 
 

"""
@app.post("/books", status_code=status.HTTP_201_CREATED)
async def create_book(
    book_data: BookType | list[BookType],
    background_tasks: BackgroundTasks,
    user_id: int = 1
) -> BookType | list[BookType]:
    """Create book endpoint"""
    if isinstance(book_data, list):
        for book in book_data:
            books.append(book)
        # register_activity(book.id, user_id, Actions.CREATE)
        background_tasks.add_task(register_activity, book.id, user_id, Actions.CREATE)
        return book_data
    books.append(book_data)
    
    # register_activity(books.id, user_id, Actions.CREATE)
    background_tasks.add_task(register_activity, books.id, user_id, Actions.CREATE)
    return book_data
    

 
@app.get("/books", status_code=status.HTTP_200_OK)
async def read_book(
    id: int | None = None,
    title: str | None = None,
    author: str | None = None,
    published: str | None = None,
    pages: int | None = None,
    in_stock: bool | None = None,
    price: float | None = None,
    rating: float | None = None,
) -> BookType | list[BookType] | None:
    """Get books by filter"""


@app.put("/books/{book_id}", status_code=status.HTTP_200_OK)
async def update_book(
    book_id: int, book_data: PartialBookType
) -> BookOpResponse | None:
    """Update book by id"""


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int) -> None:
    """Delete book"""


if __name__ == "main":
    uvicorn.run("main:app", host=HOST, port=PORT, reload=RELOAD)

