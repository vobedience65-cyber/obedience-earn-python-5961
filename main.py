import asyncio
import requests
import json

# Configuration
API_URL = "https://theoxicew-obedience-text-api.hf.space"
TOPICS = ["AI Trends", "Python Automation", "Crypto Arbitrage"]

async def process_topic(topic):
    print(f"[*] Processing: {topic}...")
    try:
        # Sending topic to the OBEDIENCE API for high-value refinement
        response = requests.post(API_URL, json={"text": topic}, timeout=10)
        if response.status_code == 200:
            result = response.json()
            print(f"[+] Success for {topic}: {result}")
            # Here you would save to a DB or post to a blog
            with open("passive_income_feed.txt", "a") as f:
                f.write(f"{topic}: {result}\n")
    except Exception as e:
        print(f"[!] Error processing {topic}: {e}")

async def main():
    tasks = [process_topic(topic) for topic in TOPICS]
    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())