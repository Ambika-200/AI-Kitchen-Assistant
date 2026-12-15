
# Smart Kitchen Assistant - Phase 2

## Project Overview

Smart Kitchen Assistant Phase 2 is an offline, rule-based chatbot that recommends recipes based on user ingredients, dietary preferences, cooking time and meal type.

Unlike Phase 1, this version does not use an external AI API. It uses a local knowledge base and logical inference techniques.

## Main Features

- Ingredient-based recipe recommendations
- Dietary preference checking
- Cooking-time suitability
- Meal-based recipe suggestions
- Follow-up conversation handling
- Explanation of recommendations
- Offline operation

## Knowledge Representation

The knowledge base contains facts about:
- Available ingredients
- Recipe ingredients
- Recipe dietary categories
- Recipe preparation times
- Recipe meal types

It also contains IF-THEN rules for deriving new facts.

## Inference Techniques

The project implements:

1. Unification
2. Forward chaining
3. Backward chaining
4. Resolution proof documentation

## Project Structure

- `app.py` - Streamlit chatbot interface
- `knowledge_base.py` - Facts, rules and recipe data
- `inference_engine.py` - Unification and inference algorithms
- `intent_recognition.py` - User intent recognition
- `dialogue_manager.py` - Conversation handling
- `explanation.py` - Explanation generation
- `reasoning_service.py` - Reasoning integration
- `recipes.json` - Local recipe database
- `tests/` - Inference engine tests
- `proof_execution.txt` - Forward and backward chaining examples
- `resolution_proofs.txt` - Resolution proof examples
- `comparison.md` - Phase 1 and Phase 2 comparison

## Technologies Used

- Python
- Streamlit
- JSON
- Rule-based reasoning
- First-order logic concepts

## How to Run

From the project root:

    python -m streamlit run phase2/app.py

## Run Tests

    python -m pytest phase2/tests -q

## Offline Operation

Phase 2 uses locally stored recipes and rules. It does not require an external generative AI API to produce its rule-based responses.

## Phase 1 vs Phase 2

Phase 1 uses an AI API for natural-language responses and recipe generation.

Phase 2 uses predefined knowledge and logical inference to provide explainable responses.

## Future Improvements

- Expand the recipe knowledge base.
- Improve natural-language intent recognition.
- Add more verified domain rules.
- Improve ingredient matching.
- Support more complex logical queries.
