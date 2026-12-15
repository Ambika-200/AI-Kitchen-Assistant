# SMART KITCHEN ASSISTANT

## PHASE 2 – OFFLINE RULE-BASED CHATBOT

**Project Report**

**GitHub Repository:**  
https://github.com/Ambika-200/AI-Kitchen-Assistant

**Department:** Information Science and Engineering

**College:** RV Institute of Technology and Management, Bengaluru

**Semester:** 5th Semester

**Academic Year:** 2026–2027

**Submitted by:**

1. **Name:** Ambika M  
   **USN:** 1RF25IS401

2. **Name:** Lavanya S  
   **USN:** 1RF25IS404

**Submitted to:**  
Department of Information Science and Engineering

---

# ABSTRACT

Smart Kitchen Assistant is a recipe recommendation chatbot developed to help users identify suitable recipes based on available ingredients, dietary preferences, cooking time and meal type.

The project was developed in two phases. Phase 1 uses the Gemini API to generate AI-based responses. Phase 2 implements an offline rule-based chatbot that uses a local recipe knowledge base and logical inference techniques.

The Phase 2 system uses facts, IF-THEN rules, unification, forward chaining and backward chaining to derive conclusions. It also supports conversational interaction and explanations for recommendations.

The main objective of Phase 2 is to demonstrate how an intelligent decision-making system can operate without depending on an external generative AI API at runtime.

# 1. INTRODUCTION

Artificial Intelligence is used in applications that understand user requirements and provide useful recommendations.

Recipe selection can become difficult when users have limited ingredients, specific dietary preferences or limited cooking time.

Smart Kitchen Assistant addresses this problem by recommending recipes based on user inputs.

Phase 2 focuses on knowledge representation and logical reasoning instead of relying on an external AI service.

# 2. PROBLEM STATEMENT

Users may find it difficult to select recipes that match their available ingredients, dietary requirements and time constraints.

The objective is to develop an offline chatbot that uses stored knowledge and logical rules to recommend suitable recipes and explain its decisions.

# 3. OBJECTIVES

- Develop an offline recipe recommendation chatbot.
- Represent recipe information using logical facts.
- Create IF-THEN rules for recipe decisions.
- Implement unification for variable matching.
- Implement forward chaining and backward chaining.
- Support follow-up conversations.
- Explain why a recipe is recommended.
- Compare the offline chatbot with the AI-powered Phase 1 chatbot.

# 4. SYSTEM ARCHITECTURE

The system consists of the following components:

1. User Interface
2. Intent Recognition
3. Knowledge Base
4. Inference Engine
5. Dialogue Manager
6. Explanation Module
7. Local Recipe Database

## 4.1 User Interface

The Streamlit interface accepts user ingredients, dietary preferences, cooking time and meal selection. It displays recipe recommendations and explanations.

## 4.2 Intent Recognition

This component identifies the purpose of the user's message, such as requesting a recipe or asking for an explanation.

## 4.3 Knowledge Base

The knowledge base contains recipe facts and logical rules.

Example facts:

`recipe(tomato_onion_salad)`

`recipe_diet(tomato_onion_salad,vegan)`

`recipe_time(tomato_onion_salad,5)`

Example rule:

IF food_preference(vegan)  
AND recipe_diet(X,vegan)  
THEN dietary_compatible(X)

## 4.4 Inference Engine

The inference engine applies logical reasoning to known facts and rules.

It implements:

- Unification
- Forward chaining
- Backward chaining

## 4.5 Dialogue Manager

The dialogue manager maintains conversation context and handles follow-up interactions.

## 4.6 Explanation Module

The explanation module provides reasons for recipe recommendations, including dietary compatibility and cooking-time suitability.

# 5. KNOWLEDGE REPRESENTATION

The system represents information using facts and IF-THEN rules.

The knowledge base contains 16 IF-THEN rules covering ingredient availability, dietary compatibility, cooking time, meal selection and recipe suitability.

Examples of user facts:

`available_ingredient(tomato)`

`available_ingredient(onion)`

`food_preference(vegan)`

`cooking_time(15)`

`selected_meal(lunch)`

Examples of recipe facts:

`recipe(tomato_onion_salad)`

`recipe_diet(tomato_onion_salad,vegan)`

`recipe_ingredient(tomato_onion_salad,tomato)`

`recipe_time(tomato_onion_salad,5)`

The recipe information is stored locally in `recipes.json`.

The knowledge base also contains domain rules for ingredient availability, dietary compatibility, meal types and cooking time.

# 6. INFERENCE TECHNIQUES

## 6.1 Unification

Unification matches two logical expressions by finding substitutions for variables.

Example:

`recipe_diet(X,vegan)`

`recipe_diet(tomato_onion_salad,vegan)`

Substitution:

`X = tomato_onion_salad`

## 6.2 Forward Chaining

Forward chaining starts with known facts and applies rules to derive new facts.

Example:

Known facts:

`food_preference(vegan)`

`recipe_diet(tomato_onion_salad,vegan)`

Rule:

IF food_preference(vegan)  
AND recipe_diet(X,vegan)  
THEN dietary_compatible(X)

Derived fact:

`dietary_compatible(tomato_onion_salad)`

## 6.3 Backward Chaining

Backward chaining starts with a goal and searches for rules that can prove it.

Example goal:

`dietary_compatible(tomato_onion_salad)`

The system finds the applicable rule and checks whether its conditions are satisfied by known facts.

## 6.4 Resolution

Resolution is a logical proof technique that uses clauses in Conjunctive Normal Form (CNF).

The system negates the goal and applies resolution to the available clauses. If the empty clause is obtained, the original goal is proved.

For a negative query, the system documents the absence of a successful proof and uses the domain's explicit incompatibility evidence to explain the negative result.

The resolution examples, including the resolution steps and substitutions, are documented separately in `resolution_proofs.txt`.

# 7. IMPLEMENTATION

The project is implemented using Python and Streamlit.

Important files:

- `app.py` – Main Streamlit application.
- `knowledge_base.py` – Stores facts and domain rules.
- `inference_engine.py` – Implements unification and chaining.
- `intent_recognition.py` – Identifies user intent.
- `dialogue_manager.py` – Manages conversation context.
- `explanation.py` – Generates explanations.
- `reasoning_service.py` – Coordinates reasoning operations.
- `recipes.json` – Stores local recipe information.
- `database.py` – Handles local database operations.
- `tests/test_inference.py` – Contains inference engine tests.

# 8. TESTING AND RESULTS

The project includes automated tests for the inference engine.

The previously recorded test result was:

**12 passed in 0.04 seconds.**

The chatbot was also used to demonstrate recipe recommendations based on ingredients, dietary preferences and cooking time.

Example:

**Input:**

- Ingredients: tomato, onion
- Preference: Vegan
- Cooking time: 15 minutes
- Meal: Lunch

**Recommendation:**

Tomato Onion Salad

**Total preparation time:** 5 minutes.

The system displays ingredients, cooking instructions and an explanation for the recommendation.

Forward chaining and backward chaining examples are documented in `proof_execution.txt`.

Resolution examples are documented in `resolution_proofs.txt`.

The Phase 1 and Phase 2 comparison is documented in `comparison.md` using representative outputs. The comparison outputs are illustrative examples and are not presented as verbatim recorded response logs. Accuracy scores and response times are not claimed as measured experimental results.

# 9. ADVANTAGES

- Works without an external generative AI API.
- Uses locally stored recipe information.
- Provides explainable logical decisions.
- Supports dietary preference checks.
- Uses explicit facts and rules.
- Has no per-query external AI API cost.

# 10. LIMITATIONS

- The chatbot is restricted to its stored knowledge.
- It cannot reliably answer unfamiliar questions outside its domain.
- New recipes and rules must be added manually.
- Its natural-language understanding is more limited than a generative AI chatbot.

# 11. FUTURE ENHANCEMENTS

- Expand the recipe knowledge base.
- Improve natural-language intent recognition.
- Add more dietary and allergy-related rules.
- Improve ingredient substitution suggestions.
- Support multilingual conversations.
- Improve explanations and conversational memory.

# 12. CONCLUSION

Smart Kitchen Assistant Phase 2 demonstrates how a rule-based chatbot can provide recipe recommendations using a local knowledge base and logical inference.

The implementation uses unification, forward chaining and backward chaining to derive conclusions from known facts and rules.

Unlike Phase 1, Phase 2 does not depend on an external generative AI API at runtime.

The project demonstrates the practical application of knowledge representation, inference techniques and explainable decision-making in Artificial Intelligence.

# 13. REFERENCES

1. Artificial Intelligence course materials – BCS515B.
2. Python Documentation – https://docs.python.org/3/
3. Streamlit Documentation – https://docs.streamlit.io/
4. OpenAI ChatGPT – Used as an assistance tool during development.
5. Google Gemini API documentation – https://ai.google.dev/gemini-api/docs

# 14. AI ASSISTANCE DECLARATION

ChatGPT was used for limited assistance with debugging, understanding concepts and documentation. The final implementation was reviewed by the students.

Phase 2 does not call an external generative AI API at runtime.

# SUPPORTING DOCUMENTS

The following supporting documents are submitted along with this project report:

1. `proof_execution.txt` – Forward chaining and backward chaining examples.
2. `resolution_proofs.txt` – Resolution proof examples.
3. `comparison.md` – Comparison of Phase 1 and Phase 2 using representative outputs.