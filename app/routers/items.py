from fastapi import APIRouter

router = APIRouter()

@router.get("/items")
def items():
    return {"items": ["apple", "banana", "orange"]}