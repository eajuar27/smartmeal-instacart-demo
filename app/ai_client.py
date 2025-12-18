import os
from typing import List
from openai import OpenAI

from .recipe_model import Ingredient, Recipe, GenerateDinnerRequest

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


SYSTEM_PROMPT = """
You are a meal-planning assistant.

Return a single dinner recipe as strict JSON matching this schema:

{
  "title": string,
  "servings": int,
  "time_minutes": int,
  "ingredients": [
    {"name": string, "quantity": float, "unit": string},
    ...
  ],
  "steps_markdown": [string, string, ...]
}
"""


def generate_recipe(req: GenerateDinnerRequest) -> Recipe:
    user_prompt = (
        f"Create one realistic dinner recipe for {req.servings} servings. "
        f"Dietary notes: {req.dietary_notes}. "
        f"Cuisine preference (if provided): {req.cuisine_preference or 'any'}."
    )

    completion = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        response_format={"type": "json_object"},
    )

    data = completion.output[0].content[0].text  # JSON string
    import json

    obj = json.loads(data)

    ingredients: List[Ingredient] = [
        Ingredient(
            name=i["name"],
            quantity=i.get("quantity"),
            unit=i.get("unit"),
        )
        for i in obj["ingredients"]
    ]

    recipe = Recipe(
        title=obj["title"],
        servings=obj["servings"],
        time_minutes=obj["time_minutes"],
        ingredients=ingredients,
        steps_markdown=obj["steps_markdown"],
    )
    return recipe
