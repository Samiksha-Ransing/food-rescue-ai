import requests

print("🌱 FOOD RESCUE AI SYSTEM (FINAL PROFESSIONAL VERSION)\n")

# ---------------- INPUT ----------------
food_input = input("Enter food items (e.g. rice, dal, milk): ").lower()
qty_input = input("Enter total quantity (kg/litre or number): ")
hours = float(input("Hours since cooked: "))

# ---------------- PARSE FOOD ----------------
foods = [f.strip() for f in food_input.replace(" and ", ",").split(",")]

# ---------------- FOOD INTELLIGENCE ----------------
food_life = {
    "rice": 6, "dal": 5, "bread": 5,
    "vegetable": 5, "curry": 4,
    "milk": 2, "meat": 2, "curd": 3
}

food_unit = {
    "rice": "kg", "dal": "kg", "bread": "kg",
    "vegetable": "kg", "curry": "kg",
    "milk": "litre", "meat": "kg", "curd": "kg"
}

# ---------------- SMART QUANTITY ----------------
try:
    total_qty = float(qty_input)
except:
    total_qty = len(foods)  # fallback

qty_map = {f: total_qty / len(foods) for f in foods}

# ---------------- RISK ENGINE ----------------
avg_life = sum(food_life.get(f, 4) for f in foods) / len(foods)

risk_score = (hours / avg_life) * 100

if total_qty >= 5:
    risk_score *= 1.3
elif total_qty >= 2:
    risk_score *= 1.1

# ---------------- DECISION ENGINE ----------------
if risk_score <= 40:
    level = "🟢 SAFE"
    decision = "Eat / Donate"
elif risk_score <= 70:
    level = "🟡 CAUTION"
    decision = "Use Soon"
elif risk_score <= 100:
    level = "🟠 HIGH RISK"
    decision = "Avoid Eating"
else:
    level = "🔴 UNSAFE"
    decision = "Discard"

# ---------------- AI CALL ----------------
API_KEY = "OPENROUTER_API_KEY"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

prompt = f"""
You are Food Rescue AI for SDG 12.

Food: {foods}
Quantity: {qty_map}
Hours: {hours}
Risk Score: {risk_score:.2f}
Decision: {decision}

Respond in:
1. Safety explanation
2. Action
3. Storage advice
4. Environmental impact
5. Waste reduction tip
"""

try:
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json={
            "model": "meta-llama/llama-3-8b-instruct",
            "messages": [{"role": "user", "content": prompt}]
        }
    )

    result = response.json()
    ai_output = result["choices"][0]["message"]["content"]

except:
    ai_output = "⚠ AI unavailable. Using offline analysis only."

# ---------------- OUTPUT ----------------
print("\n🌍 FOOD RESCUE AI REPORT")
print("-----------------------------------")
print("Food Items:", foods)

for f in foods:
    print(f"{f.capitalize()}:", qty_map[f], food_unit.get(f, "kg"))

print("\nAverage Shelf Life:", round(avg_life, 2))
print("🍽 Safety Level:", level)
print("⚠ Risk Score:", round(risk_score, 2))
print("🧠 Decision:", decision)

print("\n🤖 AI ANALYSIS:\n")
print(ai_output)

print("\n🌱 SDG IMPACT: Reduces food waste & improves sustainability")
🌱 FOOD RESCUE AI SYSTEM (FINAL PROFESSIONAL VERSION)

Enter food items (e.g. rice, dal, milk): rice,dal
Enter total quantity (kg/litre or number): 3
Hours since cooked: 5

🌍 FOOD RESCUE AI REPORT
-----------------------------------
Food Items: ['rice', 'dal']
Rice: 1.5 kg
Dal: 1.5 kg

Average Shelf Life: 5.5
🍽 Safety Level: 🟠 HIGH RISK
⚠ Risk Score: 100.0
🧠 Decision: Avoid Eating

🤖 AI ANALYSIS:

Here's my response as Food Rescue AI for SDG 12:

**Safety explanation (1):**
The high Risk Score of 100.00 indicates a high risk of foodborne illness. The risk is due to the combination of the food items (rice and dal) and their quantity (1.5 units). Consuming this food may lead to a range of negative health effects, from mild discomfort to severe illness. It is essential to take immediate action to avoid eating this food.

**Action (2):**
Avoid Eating: It is crucial to discard this perishable food to prevent the risk of foodborne illness. Act quickly to prevent further risk to public health.

**Storage advice (3):**
Proper Storage is crucial to maintain the quality and safety of food. In this case, it is essential to discard the rice and dal as they pose a high risk of foodborne illness. Proper storage, in this case, means not storing them.

**Environmental impact (4):**
The environmental impact of discarding this food is relatively low, as the potential harm to human health takes precedence. However, it is essential to note that reducing food waste can significantly contribute to environmental conservation.

**Waste reduction tip (5):**
Reducing food waste is a critical step in achieving Sustainable Development Goal 12 (SDG 12). To reduce food waste, follow these simple tips: Store food properly, label and date food, use "first in, first out" inventory management, and plan meals and shopping trips carefully. By taking these steps, you can help reduce food waste and contribute to a more sustainable future.

🌱 SDG IMPACT: Reduces food waste & improves sustainability
