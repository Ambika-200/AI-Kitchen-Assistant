
import json
from pathlib import Path

RECIPE_FILE = Path(__file__).with_name("recipes.json")

# Add your own verified domain rules here.

RULES = [
    {
        "conditions": ["available_ingredient(X)"],
        "result": "ingredient_available(X)"
    },
    {
        "conditions": ["food_preference(vegan)", "recipe_diet(X,vegan)"],
        "result": "dietary_compatible(X)"
    },
    {
        "conditions": ["food_preference(vegetarian)", "recipe_diet(X,vegetarian)"],
        "result": "dietary_compatible(X)"
    },
    {
        "conditions": ["food_preference(vegetarian)", "recipe_diet(X,vegan)"],
        "result": "dietary_compatible(X)"
    },
    {
        "conditions": ["recipe(X)"],
        "result": "known_recipe(X)"
    },
    {
        "conditions": ["recipe_ingredient(X,Y)"],
        "result": "requires_ingredient(X,Y)"
    },
    {
        "conditions": ["recipe_diet(X,vegan)"],
        "result": "vegan_recipe(X)"
    },
    {
        "conditions": ["recipe_diet(X,vegetarian)"],
        "result": "vegetarian_recipe(X)"
    },
    {
        "conditions": ["recipe_meal(X,lunch)"],
        "result": "lunch_recipe(X)"
    },
    {
        "conditions": ["recipe_meal(X,dinner)"],
        "result": "dinner_recipe(X)"
    },
    {
        "conditions": ["recipe_meal(X,breakfast)"],
        "result": "breakfast_recipe(X)"
    },
    {
        "conditions": ["recipe_time(X,T)"],
        "result": "has_cooking_time(X,T)"
    },
    {
        "conditions": ["recipe_diet(X,vegan)"],
        "result": "plant_based_recipe(X)"
    },
    {
        "conditions": ["recipe_diet(X,vegetarian)"],
        "result": "meat_free_recipe(X)"
    },
        {
        "conditions": ["recipe(X)"],
        "result": "available_recipe(X)"
    },
    {
        "conditions": [
            "food_preference(vegan)",
            "recipe_ingredient(X,paneer)"
        ],
        "result": "dietary_incompatible(X)"
    }]



def get_rules():
    """Return all domain rules."""
    return RULES


def normalize_ingredients(ingredient_text):
    """Convert comma-separated ingredients into a clean list."""
    if not ingredient_text:
        return []

    return sorted({
        item.strip().lower()
        for item in ingredient_text.split(",")
        if item.strip()
    })


def build_user_facts(ingredients, preference, cooking_time, meal):
    """Convert user input into logical facts."""
    facts = []

    for ingredient in normalize_ingredients(ingredients):
        facts.append(
            f"available_ingredient({ingredient.replace(' ', '_')})"
        )

    facts.append(f"food_preference({preference.strip().lower()})")

    time_value = (
        cooking_time.strip()
        .lower()
        .replace("minutes", "")
        .replace("minute", "")
        .strip()
    )

    facts.append(f"cooking_time({time_value})")
    facts.append(f"selected_meal({meal.strip().lower()})")

    return facts


def add_ingredient(facts, ingredient):
    """Add an ingredient to the user's known facts."""
    ingredient = ingredient.strip().lower().replace(" ", "_")

    if not ingredient:
        return facts

    fact = f"available_ingredient({ingredient})"

    if fact not in facts:
        facts.append(fact)

    return facts


def remove_ingredient(facts, ingredient):
    """Remove an ingredient from the user's known facts."""
    ingredient = ingredient.strip().lower().replace(" ", "_")
    fact = f"available_ingredient({ingredient})"

    if fact in facts:
        facts.remove(fact)

    return facts


def load_recipes():
    """Load recipes from the local JSON knowledge base."""
    with RECIPE_FILE.open("r", encoding="utf-8-sig") as file:
        data = json.load(file)

    return data.get("recipes", [])


def find_recipe_by_name(recipe_name):
    """Find a recipe using its name."""
    search_name = recipe_name.strip().lower()

    for recipe in load_recipes():
        if recipe.get("name", "").lower() == search_name:
            return recipe

    return None


def build_recipe_facts():
    """Convert local recipe data into logical facts."""
    facts = []

    for recipe in load_recipes():
        recipe_name = recipe["name"].lower().replace(" ", "_")

        facts.append(f"recipe({recipe_name})")

        diet_type = recipe.get("diet_type", "unknown").lower()
        facts.append(f"recipe_diet({recipe_name},{diet_type})")

        for ingredient in recipe["ingredients"]:
            ingredient_name = ingredient.lower().replace(" ", "_")
            facts.append(
                f"recipe_ingredient({recipe_name},{ingredient_name})"
            )

        for meal in recipe["meal_types"]:
            facts.append(
                f"recipe_meal({recipe_name},{meal.lower()})"
            )

        facts.append(
            f"recipe_time({recipe_name},{recipe['total_time']})"
        )

    return facts


def build_complete_knowledge(ingredients, preference, cooking_time, meal):
    """Combine user facts and local recipe facts."""
    user_facts = build_user_facts(
        ingredients,
        preference,
        cooking_time,
        meal
    )

    recipe_facts = build_recipe_facts()

    return user_facts + recipe_facts
