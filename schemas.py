from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, examples=["Deploy FastAPI on Seenode"])
    description: str | None = Field(default=None, examples=["Connect managed PostgreSQL and verify persistence"])
    completed: bool = Field(default=False)


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    completed: bool
    created_at: datetime


class HealthResponse(BaseModel):
    status: str
    database: str
