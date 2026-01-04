import requests
from openai import OpenAI

client = OpenAI(api_key='Please write your key')

print("Educational purpose only. Not financial advice.\n")

def get_crypto_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 100,
        "page": 1
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def estimate_trend(change):
    if change >= 10:
        return "Strong upward momentum"
    elif change >= 5:
        return "Standard growth"
    else:
        return "Weak upward trend"

def ai_feedback(coin_name, change_24h, trend):
    message = (
        "You are a crypto trading analyst. "
        "Give simple educational analysis. "
        "Do NOT say buy or sell.\n\n"
        f"Coin: {coin_name}\n"
        f"24h Change: {change_24h:.2f}%\n"
        f"Trend: {trend}\n"
        "Explain momentum, risk, and possible short-term scenarios "
        "without predicting profits or losses."
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": message}
        ]
    )

    return response.choices[0].message.content.strip()

def accomplish():
    data = get_crypto_data()
    number = int(input("How many top rising coins do you want to see? (1-100): "))

    gainers = []
    for coin in data:
        change = coin["price_change_percentage_24h"]
        if change is not None and change > 0:
            gainers.append(coin)

    if len(gainers) == 0:
        print("No cryptocurrencies are currently gaining.")
        return None

    if number > len(gainers):
        number = len(gainers)

    top_gainers = []
    for _ in range(number):
        highest = gainers[0]
        for coin in gainers:
            if coin["price_change_percentage_24h"] > highest["price_change_percentage_24h"]:
                highest = coin
        top_gainers.append(highest)
        gainers.remove(highest)

    print("\n Top Rising Cryptocurrencies:\n")

    with open("top_crypto_gainers.txt", "w") as file:
        file.write("Top Rising Cryptocurrencies (24h)\n")
        file.write("Educational analysis only. Not financial advice.\n\n")

        count = 1
        for coin in top_gainers:
            change = coin["price_change_percentage_24h"]
            trend = estimate_trend(change)
            feedback = ai_feedback(coin["name"], change, trend)

            print(count, ".", coin["name"], "(", coin["symbol"].upper(), ")")
            print("   Price: $", coin["current_price"])
            print("   24h Change:", round(change, 2), "%")
            print("   Trend:", trend)
            print("   AI Insight:", feedback, "\n")

            file.write(
                f"{count}. {coin['name']} ({coin['symbol'].upper()})\n"
                f"Price: ${coin['current_price']}\n"
                f"24h Change: {change:.2f}%\n"
                f"Trend: {trend}\n"
                f"AI Insight: {feedback}\n\n"
            )

            count += 1
accomplish()
