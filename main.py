from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import DiscountModel
from datetime import datetime

router = APIRouter(prefix="/discounts", tags=["Discounts"])


def delete_discount(db: Session, discount_id: int):
    discount = (
        db.query(DiscountModel)
        .filter(DiscountModel.id == discount_id)
        .first()
    )

    if not discount:
        raise HTTPException(
            status_code=404,
            detail="Discount not found"
        )

    db.delete(discount)
    db.commit()


@router.delete("/{discount_id}")
def delete_discount_api(
    discount_id: int,
    db: Session = Depends(get_db)
):
    delete_discount(db, discount_id)

    return {
        "statusCode": 200,
        "message": "Delete discount successfully",
        "error": None,
        "data": None,
        "path": f"/discounts/{discount_id}",
        "timestamp": datetime.now().isoformat()
    }