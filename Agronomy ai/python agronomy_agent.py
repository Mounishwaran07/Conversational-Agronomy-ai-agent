import pandas as pd

data = pd.read_csv("agronomy.csv")

print("🌱 Smart Agronomy Conversational AI Agent")
print("Ask about crop, soil, season, water, or fertilizer")
print("Type 'exit' to stop\n")

while True:
    user_input = input("You: ").lower().strip()

    if user_input == "exit":
        print("AI Agent: Thank you! Happy Farming 🌾")
        break

    answered = False

    for index, row in data.iterrows():
        crop = row['crop'].lower()

        if crop in user_input:
            answered = True

            if "soil" in user_input:
                print(f"AI Agent: {crop.capitalize()} grows well in {row['soil']} soil.")

            elif "season" in user_input:
                print(f"AI Agent: {crop.capitalize()} is grown in {row['season']} season.")

            elif "water" in user_input:
                print(f"AI Agent: {crop.capitalize()} needs {row['water']} water.")

            elif "fertilizer" in user_input:
                print(f"AI Agent: Recommended fertilizer for {crop.capitalize()} is {row['fertilizer']}.")

            else:
                print(
                    f"AI Agent: {crop.capitalize()} grows in {row['soil']} soil, "
                    f"{row['season']} season, needs {row['water']} water."
                )

            break   # 🔥 VERY IMPORTANT (stops repeating)

    if not answered:
        print("AI Agent: Sorry, crop not found in database.")