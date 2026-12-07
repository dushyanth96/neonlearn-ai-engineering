import os
import sys
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()



client = OpenAI(api_key=os.getenv("GROQ_API_KEY"),
                base_url=os.getenv("BASE_URL"),
                )



messages=[]
def bot(message):
    messages.append({
                "role": "user",
                "content": message,
            })
    chat_completion = client.chat.completions.create(
        messages=messages,
        model="openai/gpt-oss-120b",
    )
    responseText = chat_completion.choices[0].message.content
    messages.append({
        "role": "assistant",
        "content": responseText,
    })

    print(responseText)


def main():
    while True:
        message = input("Enter your message(q to quit): ").strip().lower()
        if message=='q':
            break
        bot(message)


if __name__ == '__main__':
    main()