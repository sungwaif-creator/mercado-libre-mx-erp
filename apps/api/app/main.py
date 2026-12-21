from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import health, demo, auth, corrections

app = FastAPI(
    title="Mercado Libre México ERP API",
    version="0.1.0",
    description="Internal ERP API. Platform data is simulated until live connectors are approved.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api/v1")
app.include_router(demo.router, prefix="/api/v1")
app.include_router(auth.router, prefix="/api/v1")
app.include_router(corrections.router, prefix="/api/v1")


@app.get("/")
def root():
    return {"name": "Mercado Libre México ERP API", "status": "development"}
