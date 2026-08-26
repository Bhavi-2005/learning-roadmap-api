from fastapi import FastAPI

from app.database.connection import Base, engine
from app.models.roadmap import RoadmapItem
from app.routes.roadmap import router as roadmap_router


Base.metadata.create_all(bind=engine)


from app.core.config import APP_NAME, APP_VERSION

app = FastAPI(
    title=APP_NAME,
    description="A REST API for managing learning roadmap items",
    version=APP_VERSION
)
@app.get("/")
def root():
    return {
        "message": "Learning Roadmap API is running"
    }


app.include_router(roadmap_router)