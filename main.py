from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.katalog import router as katalog_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://seu-front.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(katalog_router, prefix="/katalog", tags=["Katalog"])

@app.get("/")
def health():
    return {"status": "ok"}
