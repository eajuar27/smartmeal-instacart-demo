# SmartMeal Instacart Demo

This project is a small demo service that:

- Generates a dinner recipe using an AI model
- Converts the ingredients into a structured list
- Calls the Instacart Developer Platform to create a shoppable shopping list link
- Returns both the recipe and the Instacart link as JSON

The goal is to let a user (or a home automation system) get a "Tonight's dinner" suggestion
and then open Instacart with the required ingredients pre-loaded, so the user can choose a store
and complete checkout on Instacart.

## Stack

- Python
- FastAPI
- OpenAI API for recipe generation
- Instacart Developer Platform for shoppable links

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
