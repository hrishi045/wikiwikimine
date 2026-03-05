from fastapi import APIRouter

router = APIRouter(prefix="/pages", tags=["pages"])


@router.get("")
async def read_pages():
    return []
