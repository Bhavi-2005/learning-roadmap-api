from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field


class RoadmapCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=3,
        max_length=100
    )

    description: Optional[str] = Field(
        None,
        max_length=500
    )

    status: Literal[
        "not_started",
        "in_progress",
        "completed"
    ] = "not_started"

    priority: Literal[
        "low",
        "medium",
        "high"
    ] = "medium"


class RoadmapUpdate(BaseModel):
    title: Optional[str] = Field(
        None,
        min_length=3,
        max_length=100
    )

    description: Optional[str] = Field(
        None,
        max_length=500
    )

    status: Optional[
        Literal[
            "not_started",
            "in_progress",
            "completed"
        ]
    ] = None

    priority: Optional[
        Literal[
            "low",
            "medium",
            "high"
        ]
    ] = None


class RoadmapResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    priority: str

    model_config = ConfigDict(
        from_attributes=True
    )