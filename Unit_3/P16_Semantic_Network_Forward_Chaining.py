semantic_network = {
    "tweety": {"is_a": "bird"},
    "bird": {"is_a": "animal"},
    "animal": {"is_a": "living_thing"},
}


rules = [
    (
        (("is_a", "X", "Y"), ("is_a", "Y", "Z")),
        ("is_a", "X", "Z"),
    ),
    (
        (("is_a", "X", "bird"),),
        ("can", "X", "fly"),
    ),
    (
        (("is_a", "X", "living_thing"),),
        ("needs", "X", "food"),
    ),
]


def is_variable(value):
    return isinstance(value, str) and value[:1].isupper()


def network_to_facts(network):
    facts = set()
    for node, relations in network.items():
        for relation, target in relations.items():
            facts.add((relation, node, target))
    return facts


def match(pattern, fact, substitution):
    if len(pattern) != len(fact):
        return None
    updated = dict(substitution)
    for pattern_value, fact_value in zip(pattern, fact):
        if is_variable(pattern_value):
            if pattern_value in updated and updated[pattern_value] != fact_value:
                return None
            updated[pattern_value] = fact_value
        elif pattern_value != fact_value:
            return None
    return updated


def apply_rule(conditions, conclusion, facts):
    substitutions = [dict()]
    for condition in conditions:
        next_substitutions = []
        for substitution in substitutions:
            for fact in facts:
                matched = match(condition, fact, substitution)
                if matched is not None:
                    next_substitutions.append(matched)
        substitutions = next_substitutions

    inferred = set()
    for substitution in substitutions:
        inferred.add(tuple(substitution.get(value, value) for value in conclusion))
    return inferred


def forward_chain(initial_facts, rule_set):
    facts = set(initial_facts)
    while True:
        new_facts = set()
        for conditions, conclusion in rule_set:
            new_facts.update(apply_rule(conditions, conclusion, facts))
        new_facts -= facts
        if not new_facts:
            return facts
        facts.update(new_facts)


def main():
    inferred_facts = forward_chain(network_to_facts(semantic_network), rules)
    for fact in sorted(inferred_facts):
        print(fact)


if __name__ == "__main__":
    main()
