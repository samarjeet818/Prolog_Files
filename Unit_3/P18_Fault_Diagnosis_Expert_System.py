rules = [
    ({"engine_wont_start", "dim_lights"}, "battery_problem"),
    ({"engine_wont_start", "normal_lights", "clicking_sound"}, "starter_problem"),
    ({"engine_stalls", "low_fuel"}, "refuel_car"),
    ({"engine_overheats", "low_coolant"}, "coolant_problem"),
]


def diagnose(symptoms):
    symptom_set = set(symptoms)
    diagnoses = []
    for conditions, conclusion in rules:
        if conditions <= symptom_set:
            diagnoses.append(conclusion)
    return diagnoses or ["no_matching_fault"]


def main():
    symptoms = ["engine_wont_start", "dim_lights"]
    print("Symptoms:", ", ".join(symptoms))
    print("Diagnosis:", ", ".join(diagnose(symptoms)))


if __name__ == "__main__":
    main()
