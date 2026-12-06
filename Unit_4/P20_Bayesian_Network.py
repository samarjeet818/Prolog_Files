from itertools import product


probability_burglary = 0.001
probability_earthquake = 0.002
probability_alarm = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001,
}
probability_john_calls = {True: 0.90, False: 0.05}
probability_mary_calls = {True: 0.70, False: 0.01}


def probability(value, true_probability):
    return true_probability if value else 1 - true_probability


def joint_probability(burglary, earthquake, alarm, john_calls, mary_calls):
    return (
        probability(burglary, probability_burglary)
        * probability(earthquake, probability_earthquake)
        * probability(alarm, probability_alarm[(burglary, earthquake)])
        * probability(john_calls, probability_john_calls[alarm])
        * probability(mary_calls, probability_mary_calls[alarm])
    )


def burglary_posterior(john_calls, mary_calls):
    numerator = 0.0
    denominator = 0.0
    for burglary, earthquake, alarm in product([False, True], repeat=3):
        joint = joint_probability(
            burglary, earthquake, alarm, john_calls, mary_calls
        )
        denominator += joint
        if burglary:
            numerator += joint
    return numerator / denominator


def main():
    joint = joint_probability(True, False, True, True, False)
    posterior = burglary_posterior(True, True)
    print("P(B, not E, A, J, not M):", round(joint, 8))
    print("P(B | J, M):", round(posterior, 4))


if __name__ == "__main__":
    main()
