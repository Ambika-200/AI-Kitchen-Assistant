
import streamlit as st
from google import genai
from PIL import Image
from io import BytesIO
import json

from database import (
    initialize_database,
    create_conversation,
    save_message,
    get_all_conversations,
    get_messages,
    update_conversation_title
)


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Kitchen Assistant",
    page_icon="🍳",
    layout="wide"
)

initialize_database()


# =====================================================
# 2. SESSION STATE
# =====================================================

if "reset_counter" not in st.session_state:
    st.session_state.reset_counter = 0

if "current_conversation_id" not in st.session_state:
    st.session_state.current_conversation_id = create_conversation()


# =====================================================
# 3. EARTHY DESIGN THEME
# =====================================================

st.markdown(
    """
    <style>
    /* Main application */
    .stApp {
        background-color: #F5F0E6;
        color: #354538;
    }

    [data-testid="stMain"] {
        background-color: #F5F0E6;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #E9E8DA;
    }

    /* Headings */
    h1, h2, h3, h4 {
        color: #285943 !important;
    }

    /* General text */
    p, label {
        color: #354538;
    }

    /* Buttons */
    .stButton > button {
        background-color: #285943;
        color: white;
        border: 1px solid #285943;
        border-radius: 10px;
        padding: 8px 16px;
    }

    .stButton > button:hover {
        background-color: #3D7458;
        color: white;
        border-color: #3D7458;
    }

    /* Text input */
    .stTextInput input {
        background-color: white;
        border-radius: 8px;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        background-color: white;
        border: 1px dashed #8AA58D;
        border-radius: 12px;
        padding: 12px;
    }

    /* Chat messages */
    [data-testid="stChatMessage"] {
        background-color: white;
        border: 1px solid #E5E7DC;
        border-radius: 14px;
        padding: 12px;
    }

    /* Recipe cards */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 14px;
        border-color: #E5E7DC;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background-color: #F5F0E6;
        border-radius: 10px;
        padding: 10px;
    }

    /* Footer */
    footer {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# =====================================================
# 4. RECIPE CARD DISPLAY FUNCTION
# =====================================================

def display_recipe_response(raw_response):

    try:
        clean_response = raw_response.strip()

        # Remove Markdown JSON code fences if Gemini adds them
        if clean_response.startswith("```"):
            clean_response = clean_response.replace(
                "```json", "", 1
            )
            clean_response = clean_response.replace(
                "```", ""
            ).strip()

        data = json.loads(clean_response)

    except (json.JSONDecodeError, TypeError, AttributeError):

        # Display older conversations or non-JSON responses
        st.markdown(raw_response)
        return

    # Handle unrelated images
    if data.get("status") == "not_food":

        st.warning(
            data.get(
                "message",
                "No identifiable food was found in this image."
            )
        )
        return

    # Display identified ingredients
    identified = data.get("identified_ingredients", [])

    if identified:

        st.markdown("### 🥕 Ingredients Identified")
        st.write(", ".join(identified))

    recipes = data.get("recipes", [])

    if not recipes:

        st.info(
            data.get(
                "message",
                "No recipes were returned. Please try again."
            )
        )
        return

    st.markdown("## 🍽️ Your Recipe Collection")

    # Display each recipe in an individual card
    for index, recipe in enumerate(recipes, start=1):

        with st.container(border=True):

            st.markdown(
                f"### 🍃 {index}. {recipe.get('name', 'Recipe')}"
            )

            # Cooking time
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Preparation",
                    recipe.get("prep_time", "Not specified")
                )

            with col2:
                st.metric(
                    "Cooking",
                    recipe.get("cook_time", "Not specified")
                )

            with col3:
                st.metric(
                    "Total time",
                    recipe.get("total_time", "Not specified")
                )

            st.divider()

            # Ingredients and missing ingredients
            left, right = st.columns(2)

            with left:

                st.markdown("#### 🥗 Ingredients")

                ingredients = recipe.get("ingredients", [])

                for ingredient in ingredients:

                    if isinstance(ingredient, dict):

                        name = ingredient.get("name", "")
                        quantity = ingredient.get("quantity", "")

                        st.markdown(
                            f"- **{name}** — {quantity}"
                        )

                    else:

                        st.markdown(f"- {ingredient}")

            with right:

                st.markdown("#### 🛒 Missing Ingredients")

                missing = recipe.get("missing_ingredients", [])

                if missing:

                    for item in missing:
                        st.markdown(f"- ⚠️ {item}")

                else:

                    st.success("You have everything!")

            st.divider()

            # Cooking instructions
            st.markdown("#### 👩‍🍳 Cooking Instructions")

            steps = recipe.get("steps", [])

            for step_number, step in enumerate(steps, start=1):

                st.markdown(
                    f"**Step {step_number}.** {step}"
                )

            # Recipe assumptions
            assumptions = recipe.get("assumptions", [])

            if assumptions:

                with st.expander("ℹ️ Recipe assumptions"):

                    for assumption in assumptions:
                        st.write(f"- {assumption}")

            # Food safety
            safety = recipe.get("food_safety", [])

            if safety:

                with st.expander("🛡️ Food safety tips"):

                    for tip in safety:
                        st.write(f"- {tip}")


# =====================================================
# 5. SIDEBAR - CHAT HISTORY
# =====================================================

with st.sidebar:

    st.markdown(
        """
<div style="padding: 12px 0 20px 0;">
<div style="color: #285943; font-size: 27px; font-weight: 750;">
🍃 Kitchen AI
</div>
<div style="color: #718071; font-size: 13px; margin-top: 6px;">
Your personal cooking companion
</div>
</div>
        """,
        unsafe_allow_html=True
    )

    # New conversation
    if st.button("➕ New Chat", use_container_width=True):

        new_id = create_conversation()

        st.session_state.current_conversation_id = new_id
        st.session_state.reset_counter += 1

        st.rerun()

    st.divider()

    st.subheader("💬 Your Conversations")

    conversations = get_all_conversations()

    if not conversations:

        st.caption("No saved conversations yet.")

    for conversation in conversations:

        if st.button(
            f"📝 {conversation['title']}",
            key=f"chat_{conversation['id']}",
            use_container_width=True
        ):

            st.session_state.current_conversation_id = (
                conversation["id"]
            )

            st.session_state.reset_counter += 1

            st.rerun()


# =====================================================
# 6. MAIN HEADER
# =====================================================

st.markdown(
    """
<div style="padding: 10px 0 20px 0;">
<div style="color: #285943; font-size: 36px; font-weight: 750;">
🍃 AI Kitchen Assistant
</div>
<div style="color: #718071; font-size: 16px; margin-top: 8px;">
Your ingredients. Your preferences. Endless possibilities.
</div>
</div>
    """,
    unsafe_allow_html=True
)

st.info(
    "📸 Upload a food photo or enter your ingredients manually "
    "to discover delicious recipes."
)


# =====================================================
# 7. IMAGE UPLOAD
# =====================================================

st.subheader("🥕 Your Ingredients")

uploaded_file = st.file_uploader(
    "Upload a photo of fruits, vegetables, or other food",
    type=["jpg", "jpeg", "png"],
    key=f"ingredient_upload_{st.session_state.reset_counter}"
)

image = None
image_data = None
image_name = None

if uploaded_file:

    try:

        image_data = uploaded_file.getvalue()
        image_name = uploaded_file.name

        image = Image.open(
            BytesIO(image_data)
        ).convert("RGB")

        st.image(
            image,
            caption="Your uploaded ingredients",
            width=450
        )

    except Exception:

        st.error(
            "We couldn't open that image. Please try another."
        )

        image = None
        image_data = None
        image_name = None


# =====================================================
# 8. COOKING PREFERENCES
# =====================================================

st.subheader("⚙️ Cooking Preferences")

col1, col2 = st.columns(2)

with col1:

    food_type = st.selectbox(
        "🥗 Food preference",
        [
            "Any",
            "Vegetarian",
            "Non-vegetarian",
            "Vegan",
            "Fruit-based"
        ],
        key=f"food_type_{st.session_state.reset_counter}"
    )

with col2:

    cooking_time = st.selectbox(
        "⏱️ Available cooking time",
        [
            "15 minutes",
            "30 minutes",
            "45 minutes",
            "60 minutes"
        ],
        key=f"cooking_time_{st.session_state.reset_counter}"
    )

extra_ingredients = st.text_input(
    "🧂 Additional ingredients you have (optional)",
    placeholder="e.g. bread, rice, eggs, oil, spices",
    key=f"ingredients_{st.session_state.reset_counter}"
)


# =====================================================
# 9. GENERATE RECIPES
# =====================================================

if st.button(
    "✨ Identify Ingredients & Find Recipes",
    use_container_width=True
):

    if image is None and not extra_ingredients.strip():

        st.warning(
            "Please upload a food photo or enter ingredients manually."
        )

    else:

        try:

            api_key = st.secrets["GEMINI_API_KEY"]

            client = genai.Client(api_key=api_key)

            prompt = f"""
You are an AI Kitchen Assistant.

User's food preference: {food_type}
Maximum available cooking time: {cooking_time}

Additional ingredients entered by the user:
{extra_ingredients or "None"}

IMAGE CHECK:

- If an image is supplied, determine whether it contains
  identifiable food or ingredients.
- If it is unrelated, do not pretend it contains food.
- Never claim an ingredient is visible if you are unsure.
- If the image contains no identifiable food, return
  the not_food JSON structure shown below.
- If the user has manually entered ingredients, clearly
  distinguish those from ingredients identified in the image.

RECIPE REQUIREMENTS:

1. Suggest exactly 3 suitable recipes when possible.

2. Strictly follow the dietary preference:

   - Vegetarian: No meat, fish, or seafood.
   - Non-vegetarian: Meat, poultry, fish, and seafood are allowed.
   - Vegan: No meat, fish, dairy, eggs, honey, or other animal products.
   - Fruit-based: Focus on recipes primarily made from fruits.
   - Any: No specific dietary restriction.

3. Never violate the selected dietary preference.

4. Aim to keep each recipe within {cooking_time}.
   If this is not feasible, clearly state the estimated time.

5. For each recipe include:
   - Recipe name
   - Preparation time
   - Cooking time
   - Total time
   - Ingredients and approximate quantities
   - Missing ingredients
   - Beginner-friendly cooking instructions
   - Assumptions
   - Food safety guidance

6. Never claim the user owns ingredients they did not mention
   or that cannot be identified in the image.

Return ONLY valid JSON. Do not use Markdown code fences.

For successful results, use this structure:

{{
  "status": "success",
  "identified_ingredients": [
    "ingredient 1",
    "ingredient 2"
  ],
  "recipes": [
    {{
      "name": "Recipe name",
      "prep_time": "10 minutes",
      "cook_time": "20 minutes",
      "total_time": "30 minutes",
      "ingredients": [
        {{
          "name": "Ingredient name",
          "quantity": "1 cup"
        }}
      ],
      "missing_ingredients": [
        "Missing ingredient"
      ],
      "steps": [
        "First cooking instruction",
        "Second cooking instruction",
        "Third cooking instruction"
      ],
      "assumptions": [
        "Any assumptions made"
      ],
      "food_safety": [
        "Relevant food safety guidance"
      ]
    }}
  ]
}}

If the image contains no identifiable food, use:

{{
  "status": "not_food",
  "message": "Explain why the image cannot be used."
}}

IMPORTANT:
- Return exactly 3 recipes when ingredients are suitable.
- Follow all dietary restrictions and cooking-time requirements.
- Use simple beginner-friendly instructions.
- Return valid JSON with correctly escaped strings.
"""

            with st.spinner(
                "👩‍🍳 Checking ingredients and preparing recipes..."
            ):

                contents = [prompt]

                if image is not None:
                    contents.append(image)

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents
                )

            result = response.text or (
                "The AI did not return a text response. Please try again."
            )

            # Save user message and uploaded image
            conversation_id = (
                st.session_state.current_conversation_id
            )

            user_message = f"""
Food preference: {food_type}

Cooking time: {cooking_time}

Ingredients entered: {extra_ingredients or 'None'}
"""

            save_message(
                conversation_id,
                "user",
                user_message,
                image_data=image_data,
                image_name=image_name
            )

            # Save assistant response
            save_message(
                conversation_id,
                "assistant",
                result
            )

            # Create conversation title
            if extra_ingredients.strip():

                title = (
                    f"Recipes: {extra_ingredients.strip()[:30]}"
                )

            elif image_name:

                title = (
                    f"Recipes: {image_name[:30]}"
                )

            else:

                title = "Recipe Ideas"

            update_conversation_title(
                conversation_id,
                title
            )

            st.success(
                "Your conversation and uploaded image have been saved!"
            )

            st.rerun()

        except KeyError:

            st.error(
                "Gemini API key not found. Check "
                ".streamlit/secrets.toml."
            )

        except Exception as e:

            st.error(
                "Something went wrong. Check your API configuration, "
                "model availability, and usage limits."
            )

            st.caption(f"Technical details: {e}")


# =====================================================
# 10. DISPLAY COMPLETE CONVERSATION HISTORY
# =====================================================

st.divider()

st.subheader("💬 Your Conversation")

current_id = st.session_state.current_conversation_id

messages = get_messages(current_id)

if messages:

    for message in messages:

        with st.chat_message(message["role"]):

            # Display previously uploaded image
            if message["image_data"] is not None:

                try:

                    saved_image = Image.open(
                        BytesIO(message["image_data"])
                    )

                    st.image(
                        saved_image,
                        caption=(
                            message["image_name"]
                            or "Uploaded ingredients"
                        ),
                        width=400
                    )

                except Exception:

                    st.warning(
                        "This saved image could not be displayed."
                    )

            # Display assistant recipe cards
            if message["role"] == "assistant":

                display_recipe_response(
                    message["content"]
                )

            else:

                st.markdown(
                    message["content"]
                )

else:

    # Welcome screen for a new conversation
    st.markdown(
        """
<div style="background: #FFFFFF; border: 1px solid #E5E7DC; border-radius: 16px; padding: 25px; text-align: center;">
<div style="font-size: 36px;">🥑</div>
<div style="color: #285943; font-size: 19px; font-weight: 650; margin-top: 8px;">
Ready to cook something delicious?
</div>
<div style="color: #718071; font-size: 14px; margin-top: 8px;">
Upload your ingredients and let your AI cooking companion find recipes for you.
</div>
</div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# 11. FOOTER
# =====================================================

st.divider()

st.caption(
    "🍃 AI Kitchen Assistant | Please verify ingredients "
    "and cooking instructions before preparing a recipe."
)
