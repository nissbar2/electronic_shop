from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import products, auth

app = FastAPI(title="Electronic Shop API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(products.router, prefix="/api/products", tags=["products"])
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])

@app.get("/")
def root():
    return {"status": "ok", "service": "electronic-shop-api"}
