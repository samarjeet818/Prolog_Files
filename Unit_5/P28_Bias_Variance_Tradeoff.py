training_data = [(value, value * value) for value in range(-4, 5)]
validation_data = [(-3.5, 12.25), (-1.5, 2.25), (1.5, 2.25), (3.5, 12.25)]


def predict(value, complexity):
    if complexity == "low":
        return 0
    if complexity == "medium":
        return value * value
    # The high-complexity model memorizes the training points and is unstable between them.
    if value in range(-4, 5):
        return value * value
    return value * value + 12


def mean_squared_error(rows, complexity):
    errors = [(predict(value, complexity) - actual) ** 2 for value, actual in rows]
    return sum(errors) / len(errors)


def main():
    for complexity in ["low", "medium", "high"]:
        training_error = mean_squared_error(training_data, complexity)
        validation_error = mean_squared_error(validation_data, complexity)
        print(f"{complexity.title()} complexity model")
        print(f"  Training MSE:   {training_error:.2f}")
        print(f"  Validation MSE: {validation_error:.2f}")


if __name__ == "__main__":
    main()
