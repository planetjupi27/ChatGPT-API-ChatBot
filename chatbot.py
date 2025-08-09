import openai
import os

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chat():
    print("ChatGPT Bot (type 'exit' to quit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a smelly."},
                    {"role": "user", "content": user_input}
                ]
            )
            reply = response.choices[0].message.content
            print("Bot:", reply)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    chat()