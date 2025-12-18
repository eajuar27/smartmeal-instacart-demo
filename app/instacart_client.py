import os
from typing import Dict, Any, List

import requests

from .recipe_model import Recipe


class InstacartClient:
    def __init__(self) -> None:
        self.api_key = os.environ.get("INSTACART_API_KEY")
        self.base_url = os.environ.get("INSTACART_BASE_URL", "https://api.instacart.com")
        if not self.api_key:
            raise RuntimeError("INSTACART_API_KEY not set")

    def _headers(self) -> Dict[str, str]:
        return {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }

    def create_shopping_list_link(self, recipe: Recipe) -> str:
        """
        Create a shoppable Instacart shopping list link from the recipe ingredients.

        The exact endpoint and payload fields should be adjusted to match
        the Instacart Developer Platform documentation you receive.
        """
        items: List[Dict[str, Any]] = []
        for ing in recipe.ingredients:
            items.append(
                {
                    "description": ing.name,
                    "quantity": ing.quantity,
                    "unit": ing.unit,
                }
            )

        payload: Dict[str, Any] = {
            "title": recipe.title,
            "items": items,
        }

        url = f"{self.base_url}/idp/v1/products/products_link"
        resp = requests.post(url, headers=self._headers(), json=payload, timeout=15)
        resp.raise_for_status()
        data = resp.json()

        instacart_url = data.get("url")
        if not instacart_url:
            raise RuntimeError(f"Unexpected Instacart response: {data}")

        return instacart_url
