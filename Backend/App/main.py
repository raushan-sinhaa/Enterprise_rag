from fastapi import FastAPI
from contextlib import asynccontextmanager

# Routers
from Api.Chat import router as chat_router
from Api.Upload import router as upload_router
from Api.Auth import router as auth_router
from Api.Compare import router as compare_router
from Api.ImageUpload import router as image_router
from Api.MultiDocument import router as multi_router
from Api.Summary import router as summary_router
from Api.History import router as history_router
from Api.Documents import router as document_router

# Database
from Services.Database import engine, Base

# Models (IMPORTANT: registers tables)
import Models

# -----------------------------
# Lifespan (DB initialization)
# -----------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    print("Database Initialized")
    yield


# -----------------------------
# FastAPI App
# -----------------------------
app = FastAPI(
    title="Enterprise RAG",
    version="1.0.0",
    lifespan=lifespan
)


# -----------------------------
# CORS (IMPORTANT for frontend)
# -----------------------------
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Routers
# -----------------------------
app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(upload_router)
app.include_router(compare_router)
app.include_router(image_router)
app.include_router(multi_router)
app.include_router(summary_router)
app.include_router(history_router)
app.include_router(document_router)


# -----------------------------
# Health Check
# -----------------------------
@app.get("/")
def home():
    return {
        "message": "Enterprise RAG Running",
        "version": "1.0.0",
        "status": "healthy"
    }