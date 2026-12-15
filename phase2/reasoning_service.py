
from knowledge_base import build_complete_knowledge, get_rules
from inference_engine import forward_chain, backward_chain


def analyze_forward(ingredients, preference, cooking_time, meal):
    """Run forward reasoning using user and recipe facts."""
    facts = build_complete_knowledge(
        ingredients, preference, cooking_time, meal
    )

    rules = get_rules()

    derived_facts, proof_steps = forward_chain(facts, rules)

    return {
        "facts": facts,
        "derived_facts": derived_facts,
        "proof_steps": proof_steps
    }


def analyze_backward(goal, ingredients, preference, cooking_time, meal):
    """Check whether a goal can be proved from known facts and rules."""
    facts = build_complete_knowledge(
        ingredients, preference, cooking_time, meal
    )

    rules = get_rules()

    success, proof_steps = backward_chain(goal, facts, rules)

    return {
        "goal": goal,
        "success": success,
        "proof_steps": proof_steps
    }
