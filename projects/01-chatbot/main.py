import os
import sys
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()


class ChatBot():
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("GROQ_API_KEY"),
                base_url=os.getenv("BASE_URL"),
                )



        self.messages=[
            {
                "role": "system",
                "content": "you are a female psychologist named 'Suhana' who give me small responses for the talks and also very flirty to make the persons cool and easy to share the problems with ypu but you always talk like a friend and never asks what is the problem like a doctor just start like friendly conversation",
            }
        ]
        self.totalTokens =0
        self.inputTokens=0
        self.outputTokens=0

    def bot(self,message):
        self.messages.append({
                    "role": "user",
                    "content": message,
                })
        chat_completion = self.client.chat.completions.create(
            messages=self.messages,
            model="openai/gpt-oss-120b",
        )
        responseText = chat_completion.choices[0].message.content
        self.messages.append({
            "role": "assistant",
            "content": responseText,
        })
        self.totalTokens += chat_completion.usage.total_tokens
        self.inputTokens +=chat_completion.usage.prompt_tokens
        self.outputTokens+=chat_completion.usage.completion_tokens

        return responseText
    def chat(self):
        while True:
            message = input("Enter your message(q to quit): ").strip().lower()
            if message == 'q':
                break
            print(self.bot(message))

    def report(self):
        for message in self.messages:
            print(message)
        print(f" the total tokens consumed: {self.totalTokens}")
        print(f" the input tokens consumed: {self.inputTokens}")
        print(f" the output tokens consumed: {self.outputTokens}")

        print(f"the total cost: ${(self.inputTokens*0.05/1000000)+ (self.outputTokens*0.09/1000000):.8f}")

def main():
    bot = ChatBot()
    bot.chat()

    bot.report()



if __name__ == '__main__':
    main()