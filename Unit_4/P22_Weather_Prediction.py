weather_priors = {
    "sunny": 0.50,
    "rainy": 0.30,
    "cloudy": 0.20,
}


observation_probabilities = {
    "sunny": {
        "humidity": {"high": 0.20, "low": 0.80},
        "temperature": {"warm": 0.80, "cool": 0.20},
    },
    "rainy": {
        "humidity": {"high": 0.85, "low": 0.15},
        "temperature": {"warm": 0.30, "cool": 0.70},
    },
    "cloudy": {
        "humidity": {"high": 0.60, "low": 0.40},
        "temperature": {"warm": 0.45, "cool": 0.55},
    },
}


def predict_weather(humidity, temperature):
    scores = {}
    for weather, prior in weather_priors.items():
        scores[weather] = (
            prior
            * observation_probabilities[weather]["humidity"][humidity]
            * observation_probabilities[weather]["temperature"][temperature]
        )
    total = sum(scores.values())
    posteriors = {weather: score / total for weather, score in scores.items()}
    prediction = max(posteriors, key=posteriors.get)
    return prediction, posteriors


def main():
    prediction, posteriors = predict_weather("high", "cool")
    print("Predicted weather:", prediction)
    for weather, probability in posteriors.items():
        print(f"P({weather} | observations): {probability:.4f}")


if __name__ == "__main__":
    main()
