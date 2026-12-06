import os
import sys
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()



client = OpenAI(api_key=os.getenv("GROQ_API_KEY"),
                base_url=os.getenv("BASE_URL"),
                )




def bot(message):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": message,
            }
        ],
        model="openai/gpt-oss-120b",
    )

    print(chat_completion.choices[0].message.content)
def main():
    while True:
        message = input("Enter your message: ")
        bot(message)


if __name__ == '__main__':
    main()