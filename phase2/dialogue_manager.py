import re


def ask_about_ingredient(ingredient):
    return f"Do you have {ingredient} available?"


def set_pending_ingredient(state, ingredient):
    state["pending_ingredient"] = ingredient


def resolve_ingredient_answer(answer, state):
    ingredient = state.get("pending_ingredient")

    if not ingredient:
        return {
            "status": "no_pending_question",
            "ingredient": None
        }

    text = answer.strip().lower()

    yes_patterns = [
        r"^yes\b",
        r"^yeah\b",
        r"^yep\b",
        r"^i have\b",
        r"^available\b"
    ]

    no_patterns = [
        r"^no\b",
        r"^nope\b",
        r"^not available\b",
        r"^i don't have\b",
        r"^i do not have\b"
    ]

    if any(re.search(pattern, text) for pattern in yes_patterns):
        state.pop("pending_ingredient", None)
        return {
            "status": "available",
            "ingredient": ingredient
        }

    if any(re.search(pattern, text) for pattern in no_patterns):
        state.pop("pending_ingredient", None)
        return {
            "status": "unavailable",
            "ingredient": ingredient
        }

    return {
        "status": "unclear",
        "ingredient": ingredient
    }
