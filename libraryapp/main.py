from fastapi import FastAPI
from libraryapp.database import Base, engine
from libraryapp.routers import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Management System",
    version="1.0.0"
)

app.include_router(router)
