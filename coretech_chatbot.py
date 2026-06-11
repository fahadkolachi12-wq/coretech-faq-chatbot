import csv

# Load FAQ data
faq_data = []

with open("coretech_faq.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        question = row["Question"].lower()
        answer = row["Answer"]
        faq_data.append((question, answer))


def get_response(user_input):
    user_input = user_input.lower()

    best_match = None
    max_matches = 0

    # Compare keywords
    for question, answer in faq_data:

        question_keywords = set(question.split())
        user_keywords = set(user_input.split())

        matches = len(question_keywords.intersection(user_keywords))

        if matches > max_matches:
            max_matches = matches
            best_match = answer

    # Minimum keyword threshold
    if max_matches > 1:
        return best_match
    else:
        return ("Sorry, I don't have information about that. "
                "Please ask a CoreTech-related question.")


print("=" * 50)
print("Welcome to CoreTech FAQ Chatbot")
print("Type 'exit' to end the conversation.")
print("=" * 50)

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Bot: Thank you for chatting with CoreTech. Goodbye!")
        break

    response = get_response(user_input)

    print("Bot:", response)
