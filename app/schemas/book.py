#from pydantic import BaseModel, Field
from typing import Annotated
from sqlmodel import SQLModel, Field

class BookBase(SQLModel):
    title: str
    author: str
    review: Annotated[int, Field(ge=1, le=5)] = None

class BookCreate(BookBase):
    pass

class BookPublic(BookBase):
    id : int

class BookDB(BookBase, table = True):
    id : int = Field(default = None, primary_key = True)



"""class BookPatch(BaseModel):
    title: str | None = None
    author: str | None = None"""

class Book (SQLModel, table  = True):
    id: int
    title: str
    author: str
    review: Annotated[int, Field(ge=1, le=5)] #il campo review è opzionale, e pydantic controlla che oltre ad essere un intero sia compreso tra 1 e 5

    #uso questo per aggiungere dei valori aggiuntivi al nostro schema
    model_config = {"json_schema_extra":{
        "examples": [
            {
                "id" : 1,
                "title": "il nome della rosa",
                "author" : "Umberto Eco",
                "review":5
            }
        ]

    }}

books = {
    0: Book(id=0, title = "Il nome della rosa", author= "Umberto Eco", review = 3),
    1: Book(id=1, title = "Il gioco dei sei", author= "Umberto Eco", review = 5),
    2: Book(id=2, title = "Il nome della viola", author= "Umberto Eco", review = 2)
}