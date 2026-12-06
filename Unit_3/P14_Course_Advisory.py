course_catalog = {
    "Machine Learning": {
        "interests": {"ai", "data science"},
        "skills": {"python", "statistics"},
    },
    "Web Development": {
        "interests": {"web development", "software engineering"},
        "skills": {"python", "programming"},
    },
    "Cyber Security": {
        "interests": {"security", "networks"},
        "skills": {"programming", "networking"},
    },
    "Data Visualization": {
        "interests": {"data science", "design"},
        "skills": {"python", "statistics"},
    },
}


def recommend_courses(interests, skills):
    interest_set = {interest.lower() for interest in interests}
    skill_set = {skill.lower() for skill in skills}
    recommendations = []

    for course, details in course_catalog.items():
        interest_matches = interest_set & details["interests"]
        skill_matches = skill_set & details["skills"]
        score = len(interest_matches) * 2 + len(skill_matches)
        if score > 0:
            recommendations.append((course, score))

    return sorted(recommendations, key=lambda item: (-item[1], item[0]))


def main():
    interests = ["AI", "Data Science"]
    skills = ["Python", "Statistics"]
    print("Recommended electives:")
    for course, score in recommend_courses(interests, skills):
        print(f"{course} (match score: {score})")


if __name__ == "__main__":
    main()
