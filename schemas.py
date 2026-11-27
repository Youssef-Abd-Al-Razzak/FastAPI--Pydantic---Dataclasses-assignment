from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    priority: Literal["low", "medium", "high"]
    description: Optional[str] = "No description"

    @field_validator("title")
    @classmethod
    def validate_title(cls, v):
        if not v[0].isupper():
            raise ValueError("Title must start with an uppercase letter")
        return v


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=50)
    priority: Optional[Literal["low", "medium", "high"]] = None
    description: Optional[str] = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, v):
        if v is not None and not v[0].isupper():
            raise ValueError("Title must start with an uppercase letter")
        return v


class TaskResponse(BaseModel):
    task_id: int
    title: str
    priority: str
    description: str
    status: str


if __name__ == "__main__":
    task = TaskCreate(title="Write report", priority="high")
    print(task.model_dump())
    print(task.model_dump_json())
