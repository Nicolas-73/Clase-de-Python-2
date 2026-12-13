from pydantic import BaseModel, Field

class BookSchema(BaseModel):
    name:str = Field(max_length=5)
    description:str
    author:str
    editorial:str
    pages:int = Field(gt=0)
    price:float = Field(gt=0)
    stock:int = Field(gt=0)
    category_id:int