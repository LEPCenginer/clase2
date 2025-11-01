from fastapi import FastAPI
from routers import rag_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.include_router(rag_router.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
async def index():
    return {"message": "Hello, World!"}