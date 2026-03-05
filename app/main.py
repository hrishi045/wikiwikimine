from fastapi import FastAPI
from app.routers import pages, index

app = FastAPI(title="WikiWikiMine", version="1.0", summary="A personal wiki")

app.include_router(index.router)
app.include_router(pages.router)
