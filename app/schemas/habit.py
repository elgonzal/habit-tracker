from pydantic import BaseModel

class HabitCreate(BaseModel):
    name: str
    frequency: str
    target_minutes: int
