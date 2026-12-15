
import streamlit as st
import uuid
from datetime import datetime
import re

from intent_recognition import recognize_intent
from knowledge_base import load_recipes, build_user_facts
from reasoning_service import analyze_forward
from database import (
    initialize_database,
    save_message,
    get_messages,
    clear_messages
)
from explanation import explain_decision
from dialogue_manager import resolve_ingredient_answer


st.set_page_config(
    page_title="Smart Kitchen Assistant - Phase 2",
    page_icon="🍃",
    layout="centered"
)

initialize_database()

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "pending_ingredient" not in st.session_state:
    st.session_state.pending_ingredient = None

if "last_recommendation" not in st.session_state:
    st.session_state.last_recommendation = None

if "last_reasoning" not in st.session_state:
    st.session_state.last_reasoning = None


def detect_meal():
    hour = datetime.now().hour

    if 7 <= hour < 11:
        return "Breakfast"
    elif 11 <= hour < 15:
        return "Lunch"
    elif 15 <= hour < 19:
        return "Snacks"
    elif 19 <= hour < 23:
        return "Dinner"

    return "Snacks"


def recipe_is_compatible(recipe, ingredients, preference, cooking_time, meal):
    reasons = []

    available = {
        item.strip().lower()
        for item in ingredients.split(",")
        if item.strip()
    }

    required = {
        item.strip().lower()
        for item in recipe["ingredients"]
    }

    missing = sorted(required - available)

    if missing:
        reasons.append(
            "Missing ingredients: " + ", ".join(missing)
        )

    if recipe["total_time"] > int(cooking_time.split()[0]):
        reasons.append(
            "Recipe exceeds your available cooking time."
        )

    if meal not in recipe["meal_types"]:
        reasons.append(
            "Recipe does not match the selected meal."
        )

    animal_ingredients = {
        "chicken", "fish", "egg", "meat",
        "mutton", "beef", "pork"
    }

    animal_products = {
        "paneer", "milk", "curd", "cheese",
        "butter", "ghee", "honey"
    }

    if preference == "Vegan":
        if required & (animal_ingredients | animal_products):
            reasons.append(
                "Recipe contains ingredients unsuitable for a vegan preference."
            )

    elif preference == "Vegetarian":
        if required & animal_ingredients:
            reasons.append(
                "Recipe contains meat, fish or eggs."
            )

    elif preference == "Non-vegetarian":
        if not required & animal_ingredients:
            reasons.append(
                "No non-vegetarian ingredient is included in this recipe."
            )

    # Missing ingredients are allowed for partial matches.
    # Dietary preference, time and meal restrictions remain mandatory.
    critical_reasons = [
        reason for reason in reasons
        if not reason.startswith("Missing ingredients:")
    ]

    return len(critical_reasons) == 0, reasons


def create_response(question, ingredients, preference, cooking_time, meal):

    intent = recognize_intent(question)
    recipes = load_recipes()

    # Handle pending ingredient questions
    if st.session_state.pending_ingredient:

        answer = resolve_ingredient_answer(
            question,
            {
                "pending_ingredient":
                st.session_state.pending_ingredient
            }
        )

        if answer["status"] == "available":
            st.session_state.pending_ingredient = None

            return (
                f"Great! You have {answer['ingredient']}. "
                "Please click Suggest Recipe again."
            )

        if answer["status"] == "unavailable":
            st.session_state.pending_ingredient = None

            return (
                f"Okay, we will not use {answer['ingredient']}. "
                "Please try another recipe."
            )

        return "Please answer yes or no so I can continue."
    # Handle questions about a specifically named recipe
    normalized_question = re.sub(
        r"[^a-z0-9\s]", " ", question.lower()
    )

    requested_recipe = next(
        (
            recipe for recipe in recipes
            if recipe["name"].lower() in normalized_question
        ),
        None
    )

    if requested_recipe and intent == "cooking_time":

        available_time = int(cooking_time.split()[0])

        if requested_recipe["total_time"] > available_time:
            return (
                f"**No. {requested_recipe['name']} cannot be "
                f"prepared within {available_time} minutes.**\n\n"
                f"It requires {requested_recipe['total_time']} minutes "
                f"({requested_recipe['prep_time']} minutes preparation "
                f"+ {requested_recipe['cook_time']} minutes cooking)."
            )

        return (
            f"**Yes! {requested_recipe['name']} fits your time limit.**\n\n"
            f"Total time: {requested_recipe['total_time']} minutes."
        )

    if requested_recipe and intent == "cooking_instructions":

        st.session_state.last_recommendation = requested_recipe

        steps = "\n".join(
            f"{i}. {step}"
            for i, step in enumerate(requested_recipe["steps"], 1)
        )

        return f"### 👩‍🍳 {requested_recipe['name']}\n\n{steps}"

    # Explain previous recommendation
    if intent == "explanation":

        recipe = st.session_state.last_recommendation

        if recipe:
            return explain_decision(
                "recommend",
                [
                    f"{recipe['name']} was selected from the local recipe knowledge base.",
                    f"Its total preparation and cooking time is {recipe['total_time']} minutes.",
                    "The recommendation was checked against your selected preferences."
                ]
            )

        return "I haven't recommended a recipe yet. Ask me to suggest one first."

    # Display cooking instructions
    if intent == "cooking_instructions":

        recipe = st.session_state.last_recommendation

        if recipe:
            steps = "\n".join(
                f"{i}. {step}"
                for i, step in enumerate(recipe["steps"], 1)
            )

            return (
                f"### 👩‍🍳 {recipe['name']}\n\n"
                f"{steps}"
            )

        return "Please ask for a recipe recommendation first."

    # Calculate missing ingredients
    if intent == "missing_ingredients":

        recipe = st.session_state.last_recommendation

        if recipe:
            available = {
                item.strip().lower()
                for item in ingredients.split(",")
                if item.strip()
            }

            required = {
                item.strip().lower()
                for item in recipe["ingredients"]
            }

            missing = sorted(required - available)

            if missing:
                return (
                    "**Missing ingredients:**\n"
                    + "\n".join(f"- {item}" for item in missing)
                )

            return "You have all the ingredients for this recipe!"

        return "Please ask for a recipe recommendation first."

    # Build logical facts from user input
    user_facts = build_user_facts(
        ingredients,
        preference,
        cooking_time,
        meal
    )

    # Run the forward reasoning service
    reasoning_result = analyze_forward(
        ingredients,
        preference,
        cooking_time,
        meal
    )

    st.session_state.last_reasoning = reasoning_result

    suitable = []
    rejected = []

    # Evaluate available recipes
    for recipe in recipes:

        accepted, reasons = recipe_is_compatible(
            recipe,
            ingredients,
            preference,
            cooking_time,
            meal
        )

        if accepted:
            suitable.append(recipe)
        else:
            rejected.append((recipe, reasons))

    # Return a complete recipe
    if suitable:

        recipe = suitable[0]

        st.session_state.last_recommendation = recipe

        available = {
            item.strip().lower()
            for item in ingredients.split(",")
            if item.strip()
        }

        required = {
            item.strip().lower()
            for item in recipe["ingredients"]
        }

        missing = sorted(required - available)

        steps = "\n".join(
            f"{i}. {step}"
            for i, step in enumerate(recipe["steps"], 1)
        )

        missing_text = (
            ", ".join(missing)
            if missing else "None"
        )

        return (
            f"### 🍽️ {recipe['name']}\n\n"
            f"**Preparation time:** {recipe['prep_time']} minutes\n\n"
            f"**Cooking time:** {recipe['cook_time']} minutes\n\n"
            f"**Total time:** {recipe['total_time']} minutes\n\n"
            f"### 🥕 Ingredients\n"
            + "\n".join(
                f"- {item}"
                for item in recipe["ingredients"]
            )
            + f"\n\n**Missing ingredients:** {missing_text}\n\n"
            f"### 👩‍🍳 Cooking Instructions\n"
            f"{steps}\n\n"
            f"### 💡 Why I recommend it\n"
            f"- It matches your selected meal and dietary preference.\n"
            f"- It fits your available cooking time.\n"
            f"- It uses the ingredients listed in the local recipe knowledge base."
        )

    # Explain why recipes were rejected
    if rejected:

        messages = [
            "I couldn't find a complete recipe match. "
            "Here are the closest options:\n"
        ]

        for recipe, reasons in rejected:

            messages.append(
                f"### 🍽️ {recipe['name']}\n"
                + "\n".join(
                    f"- {reason}"
                    for reason in reasons
                )
            )

        return "\n\n".join(messages)

    return (
        "I couldn't find a suitable recipe "
        "in my offline knowledge base."
    )


# ---------------- USER INTERFACE ----------------

st.title("🍃 Smart Kitchen Assistant")

st.caption("Phase 2 | Offline Rule-Based Chatbot")

st.info(
    "This assistant works offline using local recipes, "
    "facts and a rule-based reasoning system. No AI API is used."
)

st.subheader("🥕 Your Ingredients")

ingredients = st.text_input(
    "What ingredients do you have?",
    placeholder="Example: tomato, onion, rice"
)

col1, col2 = st.columns(2)

with col1:
    preference = st.selectbox(
        "Food preference",
        [
            "Any",
            "Vegetarian",
            "Non-vegetarian",
            "Vegan",
            "Fruit-based"
        ]
    )

with col2:
    cooking_time = st.selectbox(
        "Available cooking time",
        [
            "15 minutes",
            "30 minutes",
            "45 minutes",
            "60 minutes"
        ]
    )

st.divider()

st.subheader("🍽️ Meal Selection")

automatic_meal = detect_meal()

st.write(
    f"Suggested meal: **{automatic_meal}**"
)

meal_mode = st.radio(
    "Meal selection",
    [
        "Automatic suggestion",
        "Choose manually"
    ],
    horizontal=True
)

if meal_mode == "Automatic suggestion":

    selected_meal = automatic_meal

else:

    selected_meal = st.selectbox(
        "Choose your meal",
        [
            "Breakfast",
            "Lunch",
            "Dinner",
            "Snacks"
        ]
    )

st.success(
    f"Selected meal: {selected_meal}"
)

st.divider()

# Suggest Recipe button
if st.button(
    "🍽️ Suggest Recipe",
    use_container_width=True
):

    question = "Suggest a recipe"

    session_id = st.session_state.session_id

    save_message(
        session_id,
        "user",
        question
    )

    response = create_response(
        question,
        ingredients,
        preference,
        cooking_time,
        selected_meal
    )

    save_message(
        session_id,
        "assistant",
        response
    )

    st.rerun()


# Chat interface
st.subheader("💬 Chat with your Kitchen Assistant")

session_id = st.session_state.session_id

messages = get_messages(session_id)

for message in messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


question = st.chat_input(
    "Ask about recipes, ingredients or cooking..."
)

if question:

    save_message(
        session_id,
        "user",
        question
    )

    response = create_response(
        question,
        ingredients,
        preference,
        cooking_time,
        selected_meal
    )

    save_message(
        session_id,
        "assistant",
        response
    )

    st.rerun()


# Show reasoning trace
if st.session_state.last_reasoning:

    with st.expander("🔍 View reasoning trace"):

        reasoning = st.session_state.last_reasoning

        st.write("**Initial facts:**")
        for fact in reasoning["facts"]:
            st.code(fact)

        st.write("**Facts after forward chaining:**")
        for fact in reasoning["derived_facts"]:
            st.code(fact)

        st.write("**Rule-derived proof steps:**")

        if reasoning["proof_steps"]:
            for step in reasoning["proof_steps"]:
                st.write(f"Applied rule: {step['rule']}")
                st.write(f"Derived: {step['derived']}")
                st.write(f"Substitutions: {step['substitutions']}")
        else:
            st.info(
                "No rule-derived conclusions yet. "
                "Add and test your domain rules in knowledge_base.py."
            )


# Clear conversation
if st.button("Clear conversation"):

    clear_messages(session_id)

    st.session_state.pending_ingredient = None
    st.session_state.last_recommendation = None
    st.session_state.last_reasoning = None

    st.rerun()


st.caption("AI Kitchen Assistant | Offline Phase 2")
