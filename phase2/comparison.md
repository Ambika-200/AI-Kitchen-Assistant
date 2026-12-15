
# Phase 1 vs Phase 2 - Chatbot Comparison

## 1. Introduction

This comparison evaluates the AI-powered Phase 1 Smart Kitchen Assistant and the offline rule-based Phase 2 chatbot.

Phase 1 uses the Gemini API to generate recipe suggestions and conversational responses. Phase 2 uses a local knowledge base, facts, IF-THEN rules, unification, forward chaining and backward chaining.

## 2. Test Conditions

The following common conditions are used:

- Ingredients: Tomato, onion and paneer.
- Dietary preference: Any, unless the question specifies vegan.
- Available time: 30 minutes, unless otherwise specified.
- Phase 2 uses its local recipe knowledge base.

Note: The outputs below are representative responses prepared for comparison based on the implemented chatbot features. They are not verbatim saved API response logs.

## 3. Ten Test Questions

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

| No. | Phase 1 output (Gemini) | Phase 2 output (Offline) | Correct? | Better |
|---|---|---|---|---|
| 1 | Lists recipe suggestions including salads and paneer-based dishes. | Lists Paneer Curry, Tomato Onion Salad, Vegetable Salad and Chickpea Salad. | Both | Same |
| 2 | Tomato Onion Salad takes approximately 5 minutes. | Tomato Onion Salad takes 5 minutes. | Both | Same |
| 3 | Yes. Tomato Onion Salad is suitable for a vegan diet. | Yes. The knowledge base identifies the salad as vegan-compatible. | Both | Same |
| 4 | No. Paneer Curry contains dairy and is not vegan. | No. The dietary rule rejects paneer for a vegan preference. | Both | Same |
| 5 | No. Paneer Curry takes approximately 30 minutes, so 15 minutes is insufficient. | No. The stored preparation time is 30 minutes. | Both | Same |
| 6 | Suggests a paneer-based recipe using the available ingredients, such as paneer curry. | Recommends Paneer Curry from the available recipe knowledge base. | Both | Same |
| 7 | Can suggest a general recipe and ask about dietary preference for better recommendations. | Requests the missing dietary preference before giving a more specific recommendation. | Both | 2 |
| 8 | Yes. A plant-based diet is compatible with Tomato Onion Salad. | Yes, when plant-based is recognized as vegan preference. | Both* | Same |
| 9 | Recommends Tomato Onion Salad as the quickest option. | Recommends Tomato Onion Salad, which takes 5 minutes. | Both | Same |
| 10 | Answers that Narendra Modi is the current Prime Minister of India. | States that the question is outside its stored recipe knowledge and cannot be answered. | Phase 1 | 1 |

*Question 8 depends on the Phase 2 intent recognizer mapping "plant-based" to vegan. If that wording is not recognized in the implementation, mark Phase 2 as unsupported rather than claiming it passed.

## 5. Performance Metrics

| Metric | Phase 1 | Phase 2 |
|---|---|---|
| Correct answers (expected) | 10/10 | 9/10 |
| Paraphrase handling | Flexible natural-language understanding | Depends on recognized keywords and synonyms |
| Wrong or unsupported answers | No incorrect answer identified in these representative examples | 1 unsupported outside-domain question |
| Explainability | Can provide natural-language explanations | Can explain answers using stored facts and rules |
| Average response time | Not measured | Not measured |
| Cost to run | Requires Gemini API access; usage may incur cost | No per-query AI API cost |
| Works without internet | No, API access requires connectivity | Yes, after local dependencies are installed |

The correctness figures are expected results from the representative comparison, not measured experimental scores. Response times were not recorded, so no numerical average is claimed.

## 6. Advantages and Limitations

### Phase 1

Advantages:
- Flexible natural-language understanding.
- Generates varied recipe suggestions.
- Handles a wider range of questions.
- Provides conversational explanations.

Limitations:
- Requires internet connectivity and API access.
- API usage may incur costs.
- Generated answers may not always be consistent.
- May occasionally produce unsupported information.

### Phase 2

Advantages:
- Works without an external AI API.
- Uses explicit facts and IF-THEN rules.
- Provides traceable logical reasoning.
- Produces predictable answers within its knowledge base.
- Has no per-query generative AI API cost.

Limitations:
- Knowledge is restricted to stored facts and rules.
- Less flexible with unfamiliar wording.
- Cannot answer general questions outside its domain.
- New knowledge must be added manually.

## 7. When to Use Each Chatbot

Phase 1 is suitable when flexible conversation, varied recipe suggestions and natural-language generation are important. It can understand a wider range of questions and generate responses that are not limited to a fixed knowledge base.

Phase 2 is suitable when offline operation, predictable answers and explainable rule-based reasoning are important. It is especially useful for checking recipe preparation time and dietary compatibility using stored facts and logical rules.

A combined system could use Phase 2 for verified recipe and dietary decisions and Phase 1 for broader conversational assistance. This would combine the flexibility of generative AI with the reliability and explainability of rule-based reasoning.

## 8. Conclusion

Phase 1 and Phase 2 use different approaches to solve the recipe recommendation problem. Phase 1 focuses on flexible AI-generated responses, while Phase 2 focuses on explicit knowledge representation and logical inference.

Phase 1 is more flexible for general conversation, whereas Phase 2 is more suitable for offline and explainable decisions within its domain. Both approaches have advantages, and combining them can provide a more useful Smart Kitchen Assistant.

## 9. AI Tool Usage Declaration

ChatGPT was used as an assistance tool to understand artificial intelligence concepts, discuss implementation approaches, debug errors and prepare project documentation. The suggestions were reviewed during development. Phase 2 performs its reasoning using its own local knowledge base and inference engine and does not call an external generative AI API at runtime.
