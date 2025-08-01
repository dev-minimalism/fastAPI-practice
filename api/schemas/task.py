from pydantic import BaseModel, Field


class TaskBase(BaseModel):
  title: str | None = Field(None, example="Task 1")


class TaskCreate(TaskBase):
  pass


class TaskCreateResponse(TaskCreate):
  id: int

  class Config:
    from_attributes = True


class Task(TaskBase):
  id: int
  done: bool = Field(False, description="완료 플래그")

  class Config:
    from_attributes = True
