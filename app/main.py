from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .recipe_model import GenerateDinnerRequest, GenerateDinnerResponse
from .ai_client import generate_recipe
from .instacart_client import InstacartClient

app = FastAPI(
    title="SmartMeal Instacart Demo",
    description="Demo service that generates a dinner recipe with AI and "
                "creates an Instacart shopping list link.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/generate_dinner", response_model=GenerateDinnerResponse)
def generate_dinner(payload: GenerateDinnerRequest) -> GenerateDinnerResponse:
    """
    Generate a dinner recipe using OpenAI and create a shoppable Instacart link.
    """
    try:
        recipe = generate_recipe(payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI generation failed: {e}")

    try:
        ic = InstacartClient()
        instacart_url = ic.create_shopping_list_link(recipe)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Instacart link creation failed: {e}")

    return GenerateDinnerResponse(recipe=recipe, instacart_url=instacart_url)
