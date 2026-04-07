import requests

def travel_planner():
    current_city = input("Enter your current city: ")
    budget = int(input("Enter budget (₹): "))
    days = int(input("Enter number of days: "))
    preference = input("Enter preference (hill/beach/city): ")

    prompt = f"""
You are an intelligent travel planner.

RULES:
- Use 80–100% of budget
- Budget logic:
  * Low budget (<10000) → nearby places
  * Medium budget (10000–60000) → within India
  * High budget (>60000) → international destinations
- Include cost breakdown
- Give max 2 lines explanation
- Keep output clean and structured

User:
City: {current_city}
Budget: {budget} INR
Days: {days}
Preference: {preference}

OUTPUT FORMAT:

Destination: <place>
Estimated Cost: <total amount>

Cost Breakdown:
Travel: <amount>
Stay: <amount>
Food: <amount>
Activities: <amount>

About:
(max 2 lines)

Plan:
Day 1: <plan>
Day 2: <plan>
... till Day {days}

(No extra text)
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()

    print("\n=== Travel Plan ===\n")
    print(data["response"].strip())


# Run function
travel_planner()