import re

INTENT_PATTERNS = {
    "explanation": [
        r"\bwhy\b",
        r"\bexplain\b",
        r"\breason\b"
    ],
    "missing_ingredients": [
        r"\bmissing ingredients\b",
        r"\bwhat else do i need\b",
        r"\bwhat ingredients.*missing\b",
        r"\bwhat ingredients.*need\b"
    ],
    "cooking_instructions": [
        r"\bhow to prepare\b",
        r"\bhow do i prepare\b",
        r"\bhow to cook\b",
        r"\bhow do i cook\b",
        r"\binstructions\b",
        r"\bsteps\b"
    ],
    "cooking_time": [
        r"\b\d+\s*minutes?\b",
        r"\bquick\b",
        r"\bfast\b",
        r"\bless time\b"
    ],
    "dietary_preference": [
        r"\bvegan\b",
        r"\bvegetarian\b",
        r"\bnon[- ]vegetarian\b",
        r"\bfruit[- ]based\b"
    ],
    "recipe_recommendation": [
        r"\bsuggest\b",
        r"\brecommend\b",
        r"\brecipe\b",
        r"\bwhat can i cook\b",
        r"\bwhat can i make\b"
    ],
    "ingredient_input": [
        r"\bi have\b",
        r"\bavailable ingredients\b",
        r"\busing\b",
        r"\bwith\b"
    ]
}


def recognize_intent(user_input):
    text = user_input.lower().strip()

    for intent, patterns in INTENT_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text):
                return intent

    return "unknown"


if __name__ == "__main__":
    test_questions = [
        "I have tomato and onion",
        "Suggest a recipe",
        "Show me vegan recipes",
        "I have 15 minutes",
        "What ingredients am I missing?",
        "How do I prepare pasta?",
        "Why did you suggest this?"
    ]

    for question in test_questions:
        print(f"Question: {question}")
        print(f"Intent: {recognize_intent(question)}")
        print("-" * 40)
