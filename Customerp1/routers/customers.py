from fastapi import APIRouter, Depends
from sqlalchemy.orm import session
from database import get_db
from model import Customer
from schema import CustomerCreate, CustomerOut


router = APIRouter(prefix="/customers", target = ['customers'])

@router.get("/", response_model=list[CustomerOut])
def get_customers(db: session = Depends(get_db)):
    return db.query(Customer).all()    

@router.post("/", response_model=CustomerOut)
def create_customer(data: CustomerCreate, db: session = Depends(get_db)):
    new_customer = Customer(name=data.name, email=data.email)
    db.add(new_customer)
    db.commit
    db.refresh(new_customer)

    return new_customer
