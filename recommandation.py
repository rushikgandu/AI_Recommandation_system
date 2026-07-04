from items import items

print("=== AI Recommendation System ===")

user_input = input("Enter your interests (comma separated): ")

user_interests = [
    interest.strip().lower()
    for interest in user_input.split(",")
]

recommendations = []

for item, tags in items.items():

    score = 0

    for interest in user_interests:
        if interest in tags:
            score += 1

    recommendations.append((item, score))

recommendations.sort(key=lambda x: x[1], reverse=True)

print("\nRecommended Items:")

for item, score in recommendations:
    if score > 0:
        print(f"{item} (Match Score: {score})")

if all(score == 0 for item, score in recommendations):
    print("No suitable recommendations found.")