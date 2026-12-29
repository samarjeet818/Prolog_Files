training_data = [
    ("Sunny", "Hot", "High", "No"),
    ("Sunny", "Hot", "Normal", "No"),
    ("Overcast", "Hot", "High", "Yes"),
    ("Rainy", "Mild", "High", "Yes"),
    ("Rainy", "Cool", "Normal", "Yes"),
    ("Rainy", "Cool", "Normal", "No"),
    ("Overcast", "Cool", "Normal", "Yes"),
    ("Sunny", "Mild", "High", "No"),
    ("Sunny", "Cool", "Normal", "Yes"),
    ("Rainy", "Mild", "Normal", "Yes"),
    ("Sunny", "Mild", "Normal", "Yes"),
    ("Overcast", "Mild", "High", "Yes"),
]
features = ["Outlook", "Temperature", "Humidity"]


def train_naive_bayes(rows):
    labels = {row[-1] for row in rows}
    model = {}
    for label in labels:
        matching = [row for row in rows if row[-1] == label]
        model[label] = {"prior": len(matching) / len(rows), "features": []}
        for column in range(len(features)):
            values = {row[column] for row in rows}
            counts = {value: sum(row[column] == value for row in matching) for value in values}
            model[label]["features"].append((counts, len(values), len(matching)))
    return model


def predict(model, sample):
    scores = {}
    for label, details in model.items():
        score = details["prior"]
        for value, (counts, value_count, label_count) in zip(sample, details["features"]):
            score *= (counts.get(value, 0) + 1) / (label_count + value_count)
        scores[label] = score
    return max(scores, key=scores.get), scores


def main():
    model = train_naive_bayes(training_data)
    sample = ("Overcast", "Mild", "High")
    prediction, scores = predict(model, sample)
    print("Features:", dict(zip(features, sample)))
    print("Predicted class:", prediction)
    for label, score in scores.items():
        print(f"Score for {label}: {score:.5f}")


if __name__ == "__main__":
    main()
