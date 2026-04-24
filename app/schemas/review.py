from pydantic import BaseModel
from typing import Annotated

class Review(BaseModel):
    review: Annotated[int, Field(ge=1, le=5, examples=[5])]