from pydantic import BaseModel, Field
from typing import List, Optional


class Ingredient(BaseModel):
    name: str = Field(..., description="Human-readable ingredient name")
    quantity: Optional[float] = Field(None, description="Numeric quantity")
    unit: Optional[str] = Field(None, description="Unit of measure (e.g. g, cup, lb)")


class Recipe(BaseModel):
    title: str
    servings: int
    time_minutes: int
    ingredients: List[Ingredient]
    steps_markdown: List[str]


class GenerateDinnerRequest(BaseModel):
    # You can extend this later (diet, cuisine, etc.)
    servings: int = 2
    dietary_notes: Optional[str] = "No special restrictions"
    cuisine_preference: Optional[str] = None


class GenerateDinnerResponse(BaseModel):
    recipe: Recipe
    instacart_url: str