
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from inference_engine import (
    unify,
    forward_chain,
    backward_chain
)


def test_variable_matches_ingredient():
    assert unify(
        "available_ingredient(X)",
        "available_ingredient(paneer)"
    ) == {"X": "paneer"}


def test_variable_matches_preference():
    assert unify(
        "food_preference(X)",
        "food_preference(vegan)"
    ) == {"X": "vegan"}


def test_different_predicates_do_not_match():
    assert unify(
        "available_ingredient(X)",
        "food_preference(vegan)"
    ) is None


def test_original_substitution_is_not_modified():
    original = {"Y": "tomato"}

    result = unify(
        "available_ingredient(X)",
        "available_ingredient(paneer)",
        original
    )

    assert result == {"Y": "tomato", "X": "paneer"}
    assert original == {"Y": "tomato"}


def test_forward_chain_keeps_initial_facts():
    facts = ["available_ingredient(paneer)"]

    result, proof = forward_chain(facts, [])

    assert result == facts
    assert proof == []


def test_unify_matches_rule_condition():
    assert unify(
        "available_ingredient(X)",
        "available_ingredient(paneer)"
    ) == {"X": "paneer"}


def test_forward_chain_derives_new_fact():
    facts = ["available_ingredient(paneer)"]

    rules = [{
        "conditions": ["available_ingredient(X)"],
        "result": "ingredient_available(X)",
        "explanation": "Ingredient is available."
    }]

    result, proof = forward_chain(facts, rules)

    assert "ingredient_available(paneer)" in result
    assert len(proof) == 1


def test_backward_chain_finds_existing_fact():
    result, proof = backward_chain(
        "available_ingredient(paneer)",
        ["available_ingredient(paneer)"],
        []
    )

    assert result is True


def test_backward_chain_derives_fact_using_rule():
    facts = ["available_ingredient(paneer)"]

    rules = [{
        "conditions": ["available_ingredient(X)"],
        "result": "ingredient_available(X)",
        "explanation": "Ingredient is available."
    }]

    result, proof = backward_chain(
        "ingredient_available(paneer)",
        facts,
        rules
    )

    assert result is True
    assert len(proof) >= 2


def test_forward_chain_derives_recipe_fact():
    facts = ["recipe(tomato_onion_salad)"]

    rules = [{
        "conditions": ["recipe(X)"],
        "result": "known_recipe(X)",
        "explanation": "A recipe in the knowledge base is a known recipe."
    }]

    result, proof = forward_chain(facts, rules)

    assert "known_recipe(tomato_onion_salad)" in result
    assert len(proof) == 1


def test_backward_chain_proves_known_recipe():
    facts = ["recipe(tomato_onion_salad)"]

    rules = [{
        "conditions": ["recipe(X)"],
        "result": "known_recipe(X)",
        "explanation": "A recipe in the knowledge base is a known recipe."
    }]

    result, proof = backward_chain(
        "known_recipe(tomato_onion_salad)",
        facts,
        rules
    )

    assert result is True
    assert len(proof) >= 2

def test_forward_chain_supports_chained_rules():
    facts = ["available_ingredient(tomato)"]

    rules = [
        {
            "conditions": ["available_ingredient(X)"],
            "result": "ingredient_available(X)"
        },
        {
            "conditions": ["ingredient_available(X)"],
            "result": "ready_ingredient(X)"
        }
    ]

    result, proof = forward_chain(facts, rules)

    assert "ingredient_available(tomato)" in result
    assert "ready_ingredient(tomato)" in result
    assert len(proof) == 2