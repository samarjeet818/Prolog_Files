from itertools import combinations


def is_variable(term):
    return isinstance(term, str) and term[:1].isupper()


def walk(term, substitution):
    while is_variable(term) and term in substitution:
        term = substitution[term]
    return term


def unify_terms(first, second, substitution):
    first = walk(first, substitution)
    second = walk(second, substitution)
    if first == second:
        return substitution
    if is_variable(first):
        updated = dict(substitution)
        updated[first] = second
        return updated
    if is_variable(second):
        updated = dict(substitution)
        updated[second] = first
        return updated
    return None


def unify_complementary(first, second):
    predicate_one, arguments_one, negative_one = first
    predicate_two, arguments_two, negative_two = second
    if predicate_one != predicate_two or negative_one == negative_two:
        return None
    if len(arguments_one) != len(arguments_two):
        return None

    substitution = {}
    for argument_one, argument_two in zip(arguments_one, arguments_two):
        substitution = unify_terms(argument_one, argument_two, substitution)
        if substitution is None:
            return None
    return substitution


def apply_substitution(literal, substitution):
    predicate, arguments, negative = literal
    return predicate, tuple(walk(argument, substitution) for argument in arguments), negative


def negate(literal):
    predicate, arguments, negative = literal
    return predicate, arguments, not negative


def resolve(first_clause, second_clause):
    resolvents = []
    for first_literal in first_clause:
        for second_literal in second_clause:
            substitution = unify_complementary(first_literal, second_literal)
            if substitution is None:
                continue
            remaining = [literal for literal in first_clause if literal != first_literal]
            remaining += [literal for literal in second_clause if literal != second_literal]
            resolvent = frozenset(
                apply_substitution(literal, substitution) for literal in remaining
            )
            resolvents.append(resolvent)
    return resolvents


def resolution_prove(knowledge_base, theorem):
    clauses = {frozenset(clause) for clause in knowledge_base}
    clauses.add(frozenset([negate(theorem)]))

    while True:
        new_clauses = set()
        for first_clause, second_clause in combinations(list(clauses), 2):
            for resolvent in resolve(first_clause, second_clause):
                if not resolvent:
                    return True
                if resolvent not in clauses:
                    new_clauses.add(resolvent)
        if not new_clauses:
            return False
        clauses.update(new_clauses)


def main():
    human_socrates = ("human", ("socrates",), False)
    all_humans_are_mortal = (
        ("human", ("X",), True),
        ("mortal", ("X",), False),
    )
    theorem = ("mortal", ("socrates",), False)
    knowledge_base = [(human_socrates,), all_humans_are_mortal]
    print("Theorem proved:", resolution_prove(knowledge_base, theorem))


if __name__ == "__main__":
    main()
