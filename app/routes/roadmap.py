from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.roadmap import RoadmapItem
from app.schemas.roadmap import (
    RoadmapCreate,
    RoadmapResponse,
    RoadmapUpdate
)


router = APIRouter(
    prefix="/roadmaps",
    tags=["Roadmaps"]
)


@router.post(
    "",
    response_model=RoadmapResponse
)
def create_roadmap(
    roadmap: RoadmapCreate,
    db: Session = Depends(get_db)
):
    new_item = RoadmapItem(
        title=roadmap.title,
        description=roadmap.description,
        status=roadmap.status,
        priority=roadmap.priority
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item


@router.get(
    "",
    response_model=list[RoadmapResponse]
)
def get_roadmaps(
    db: Session = Depends(get_db)
):
    return db.query(RoadmapItem).all()


@router.get(
    "/{roadmap_id}",
    response_model=RoadmapResponse
)
def get_roadmap(
    roadmap_id: int,
    db: Session = Depends(get_db)
):
    item = db.query(RoadmapItem).filter(
        RoadmapItem.id == roadmap_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Roadmap item not found"
        )

    return item


@router.put(
    "/{roadmap_id}",
    response_model=RoadmapResponse
)
def update_roadmap(
    roadmap_id: int,
    roadmap: RoadmapUpdate,
    db: Session = Depends(get_db)
):
    item = db.query(RoadmapItem).filter(
        RoadmapItem.id == roadmap_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Roadmap item not found"
        )

    update_data = roadmap.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)

    return item


@router.delete("/{roadmap_id}")
def delete_roadmap(
    roadmap_id: int,
    db: Session = Depends(get_db)
):
    item = db.query(RoadmapItem).filter(
        RoadmapItem.id == roadmap_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Roadmap item not found"
        )

    db.delete(item)
    db.commit()

    return {
        "message": "Roadmap item deleted successfully"
    }