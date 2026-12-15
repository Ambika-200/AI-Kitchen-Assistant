
def is_variable(term):
    return term.isupper()


def parse_expression(expression):
    predicate, arguments = expression.split("(", 1)
    arguments = arguments.rstrip(")")
    terms = [term.strip() for term in arguments.split(",")]
    return predicate.strip(), terms


def apply_substitution(term, substitutions):
    while term in substitutions:
        term = substitutions[term]
    return term


def unify(expression1, expression2, substitutions=None):
    substitutions = dict(substitutions or {})

    predicate1, args1 = parse_expression(expression1)
    predicate2, args2 = parse_expression(expression2)

    if predicate1 != predicate2 or len(args1) != len(args2):
        return None

    for arg1, arg2 in zip(args1, args2):
        arg1 = apply_substitution(arg1, substitutions)
        arg2 = apply_substitution(arg2, substitutions)

        if arg1 == arg2:
            continue

        if is_variable(arg1):
            substitutions[arg1] = arg2
        elif is_variable(arg2):
            substitutions[arg2] = arg1
        else:
            return None

    return substitutions



def forward_chain(facts, rules):
    derived_facts = list(facts)
    proof_steps = []

    changed = True

    while changed:
        changed = False

        for rule in rules:
            conditions = rule["conditions"]
            result = rule["result"]

            # Find every valid combination of substitutions.
            matches = [{}]

            for condition in conditions:
                new_matches = []

                for substitutions in matches:
                    for fact in derived_facts:
                        current = unify(
                            condition,
                            fact,
                            substitutions
                        )

                        if current is not None:
                            if current not in new_matches:
                                new_matches.append(current)

                matches = new_matches

                if not matches:
                    break

            # Derive a result for every successful match.
            for substitutions in matches:
                predicate, args = parse_expression(result)

                new_arguments = [
                    apply_substitution(arg, substitutions)
                    for arg in args
                ]

                new_fact = (
                    f"{predicate}({','.join(new_arguments)})"
                )

                if new_fact not in derived_facts:
                    derived_facts.append(new_fact)

                    proof_steps.append({
                        "rule": rule,
                        "derived": new_fact,
                        "substitutions": substitutions.copy()
                    })

                    changed = True

    return derived_facts, proof_steps




def backward_chain(goal, facts, rules, proof_steps=None, visited=None):
    if proof_steps is None:
        proof_steps = []

    if visited is None:
        visited = set()

    def prove(current_goal, substitutions, path):
        # Apply current substitutions to identify the active goal.
        predicate, arguments = parse_expression(current_goal)

        resolved_arguments = [
            apply_substitution(arg, substitutions)
            for arg in arguments
        ]

        resolved_goal = (
            f"{predicate}({','.join(resolved_arguments)})"
        )

        if resolved_goal in path:
            return False, substitutions, []

        current_path = path | {resolved_goal}

        # First check whether the goal matches a known fact.
        for fact in facts:
            current = unify(current_goal, fact, substitutions)

            if current is not None:
                step = {
                    "goal": current_goal,
                    "fact": fact,
                    "substitutions": current.copy()
                }
                return True, current, [step]

        # Try rules whose conclusions can prove this goal.
        for rule in rules:
            current = unify(
                current_goal,
                rule["result"],
                substitutions
            )

            if current is None:
                continue

            all_steps = []
            all_proved = True

            # Prove each condition using the same updated bindings.
            for condition in rule["conditions"]:
                proved, current, condition_steps = prove(
                    condition,
                    current,
                    current_path
                )

                if not proved:
                    all_proved = False
                    break

                all_steps.extend(condition_steps)

            if all_proved:
                all_steps.append({
                    "goal": current_goal,
                    "rule": rule,
                    "substitutions": current.copy()
                })

                return True, current, all_steps

        return False, substitutions, []

    success, final_substitutions, new_steps = prove(
        goal,
        {},
        visited
    )

    proof_steps.extend(new_steps)

    return success, proof_steps
