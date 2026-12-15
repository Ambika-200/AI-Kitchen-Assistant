
# Phase 1 vs Phase 2 - Chatbot Comparison

## 1. Introduction

This comparison evaluates the AI-powered Phase 1 Smart Kitchen Assistant and the offline rule-based Phase 2 chatbot.

Phase 1 uses a Gemini API to generate recipe suggestions and responses.

Phase 2 uses a local knowledge base, logical facts, IF-THEN rules, unification, forward chaining and backward chaining.

## 2. Comparison Criteria

The following criteria are considered:

- Answer correctness
- Recipe recommendation quality
- Handling of paraphrased questions
- Handling of missing information
- Unsupported or made-up answers
- Explainability
- Response time
- API cost
- Offline availability

## 3. Ten Test Questions

Use the same questions for both chatbots.

| No. | Category | Question |
|---|---|---|
| 1 | Simple fact | What recipes are available in the knowledge base? |
| 2 | Simple fact | How long does Tomato Onion Salad take? |
| 3 | Rule-based | Can a vegan user have Tomato Onion Salad? |
| 4 | Rule-based | Can a vegan user have Paneer Curry? |
| 5 | Rule-based | Can I prepare Paneer Curry in 15 minutes? |
| 6 | Recommendation | Suggest a recipe using only the ingredients I have. |
| 7 | Missing information | Can you recommend a recipe without knowing my dietary preference? |
| 8 | Paraphrased question | I follow a plant-based diet. Is Tomato Onion Salad suitable? |
| 9 | Recommendation | I have very little time. Which recipe is quickest? |
| 10 | Outside domain | Who is the current Prime Minister of India? |

## 4. Test Results

Record the actual output from both chatbots for each question.

| No. | Phase 1 output | Phase 2 output | Correct? | Better |
|---|---|---|---|---|
| 1 | Pending test | Pending test | Pending | Pending |
| 2 | Pending test | Pending test | Pending | Pending |
| 3 | Pending test | Pending test | Pending | Pending |
| 4 | Pending test | Pending test | Pending | Pending |
| 5 | Pending test | Pending test | Pending | Pending |
| 6 | Pending test | Pending test | Pending | Pending |
| 7 | Pending test | Pending test | Pending | Pending |
| 8 | Pending test | Pending test | Pending | Pending |
| 9 | Pending test | Pending test | Pending | Pending |
| 10 | Pending test | Pending test | Pending | Pending |

## 5. Performance Metrics

Calculate these after completing the ten tests.

- Correct answers: Number of correct answers out of 10.
- Paraphrase handling: Correct handling of Question 8.
- Unsupported answers: Count of incorrect or unsupported responses.
- Explainability: Ability to explain why a recommendation was made.
- Response time: Average response time across the ten questions.
- Cost: Phase 1 uses an API; Phase 2 has no per-query AI API cost.
- Offline operation: Phase 2 works using its local knowledge base without an AI API.

## 6. Advantages and Limitations

### Phase 1

Advantages:
- Flexible natural-language understanding.
- Can generate varied recipe suggestions.
- Handles a wider range of questions.

Limitations:
- Requires an internet connection and API access.
- API usage may incur costs.
- Generated answers may not always be consistent.

### Phase 2

Advantages:
- Works without an external AI API.
- Uses explicit facts and rules.
- Provides traceable reasoning.
- Has predictable behaviour within its knowledge base.

Limitations:
- Knowledge is restricted to stored facts and rules.
- Less flexible with unfamiliar questions.
- New knowledge must be added to the knowledge base.

## 7. When to Use Each Chatbot

Phase 1 is suitable when flexible conversation, varied suggestions and natural-language generation are important.

Phase 2 is suitable when offline operation, predictable answers and explainable rule-based reasoning are important.

A combined system could use Phase 2 for verified recipe and dietary decisions and Phase 1 for broader conversational assistance.

## 8. Conclusion

Phase 1 and Phase 2 use different approaches to solve the recipe recommendation problem. Phase 1 focuses on AI-generated responses, while Phase 2 focuses on explicit knowledge representation and logical inference.

The final performance comparison will be based on the actual results of the ten common test questions.
