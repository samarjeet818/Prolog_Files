rules = [
    ({"fever", "cough"}, "flu", 0.80),
    ({"fever", "body_ache"}, "viral_infection", 0.70),
    ({"sore_throat", "cough"}, "cold", 0.60),
]


def combine_confidence(first, second):
    return first + second * (1 - first)


def infer_confidence(evidence):
    conclusions = {}
    for conditions, conclusion, rule_confidence in rules:
        if conditions <= evidence.keys():
            evidence_confidence = min(evidence[condition] for condition in conditions)
            inferred_confidence = evidence_confidence * rule_confidence
            current_confidence = conclusions.get(conclusion, 0.0)
            conclusions[conclusion] = combine_confidence(
                current_confidence, inferred_confidence
            )
    return conclusions


def main():
    evidence = {"fever": 0.90, "cough": 0.80, "body_ache": 0.70}
    conclusions = infer_confidence(evidence)
    for conclusion, confidence in conclusions.items():
        print(f"{conclusion}: {confidence:.2f}")


if __name__ == "__main__":
    main()
