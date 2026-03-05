from fastapi import APIRouter

router = APIRouter(prefix="")


@router.get("/")
async def read_root():
    return {
        "message": "WikiWikiMine",
    }
