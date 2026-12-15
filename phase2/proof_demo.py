
from reasoning_service import analyze_forward, analyze_backward


print("=" * 50)
print("FORWARD CHAINING PROOF")
print("=" * 50)

forward = analyze_forward(
    "tomato, onion, salt, lemon",
    "Vegan",
    "15 minutes",
    "Lunch"
)

print("Initial facts:")
for fact in forward["facts"][:7]:
    print("  ", fact)

print("\nDerived facts:")
for fact in forward["derived_facts"][7:]:
    print("  ", fact)

print("\nForward proof steps:")
print(forward["proof_steps"])


print("\n" + "=" * 50)
print("BACKWARD CHAINING PROOF")
print("=" * 50)

backward = analyze_backward(
    "recipe(tomato_onion_salad)",
    "tomato, onion, salt, lemon",
    "Vegan",
    "15 minutes",
    "Lunch"
)

print("Goal:", backward["goal"])
print("Proved:", backward["success"])
print("Proof steps:", backward["proof_steps"])
