def diagnostic_probabilities(disease_prior, sensitivity, specificity):
    positive_probability = (
        sensitivity * disease_prior
        + (1 - specificity) * (1 - disease_prior)
    )
    posterior_probability = sensitivity * disease_prior / positive_probability
    return positive_probability, posterior_probability


def main():
    disease_prior = 0.01
    sensitivity = 0.95
    specificity = 0.90
    positive_probability, posterior_probability = diagnostic_probabilities(
        disease_prior, sensitivity, specificity
    )
    print("P(positive):", round(positive_probability, 4))
    print("P(disease | positive):", round(posterior_probability, 4))


if __name__ == "__main__":
    main()
