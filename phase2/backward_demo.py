from reasoning_service import analyze_backward

result = analyze_backward(
    "recipe(tomato_onion_salad)",
    "tomato, onion, salt, lemon",
    "Vegan",
    "15 minutes",
    "Lunch"
)

print("BACKWARD CHAINING")
print("Goal:", result["goal"])
print("Proved:", result["success"])
print("Proof steps:")

for step in result["proof_steps"]:
    print(step)