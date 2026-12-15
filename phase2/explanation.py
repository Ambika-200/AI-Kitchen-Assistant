def explain_decision(decision, reasons=None):
    """
    Converts a reasoning result into a simple explanation.
    The inference engine supplies the decision and reasons.
    """
    reasons = reasons or []

    if decision == "recommend":
        heading = "Why this recipe was recommended"
    elif decision == "reject":
        heading = "Why this recipe was not recommended"
    elif decision == "ask":
        heading = "Why more information is needed"
    else:
        heading = "Explanation"

    if not reasons:
        return heading + "\nNo explanation details are available yet."

    details = "\n".join(f"- {reason}" for reason in reasons)

    return f"{heading}\n{details}"


def explain_missing_information(item):
    return (
        f"I need more information about {item} "
        "before I can make a reliable recommendation."
    )


def explain_reasoning_steps(steps):
    if not steps:
        return "No reasoning steps have been recorded."

    explanation = ["Here is how I reached the conclusion:"]

    for number, step in enumerate(steps, start=1):
        explanation.append(f"{number}. {step}")

    return "\n".join(explanation)
