from pydantic import BaseModel


class CustomerCreate(BaseModel):
    name: str
    email: str

class CustomerOut(BaseModel):
    id: int
    name: str
    email: str


    class Config:
        from_attributes = True