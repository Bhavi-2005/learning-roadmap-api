from sqlalchemy import Column, Integer, String

from app.database.connection import Base


class RoadmapItem(Base):
    __tablename__ = "roadmap_items"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(
        String,
        nullable=False
    )

    description = Column(
        String,
        nullable=True
    )

    status = Column(
        String,
        default="not_started"
    )

    priority = Column(
        String,
        default="medium"
    )