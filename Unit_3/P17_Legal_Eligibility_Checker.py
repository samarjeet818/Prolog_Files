rules = {
    "voting": lambda person: person["age"] >= 18 and person["citizen"],
    "driving": lambda person: person["age"] >= 18 and person["has_license"],
    "employment": lambda person: person["age"] >= 18 and person["work_authorized"],
}


def check_eligibility(person):
    return {name: rule(person) for name, rule in rules.items()}


def main():
    person = {
        "name": "Aman",
        "age": 20,
        "citizen": True,
        "has_license": True,
        "work_authorized": True,
    }
    results = check_eligibility(person)
    for eligibility, allowed in results.items():
        print(f"Eligible for {eligibility}: {allowed}")


if __name__ == "__main__":
    main()
