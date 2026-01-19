from openai import OpenAI
from dotenv import load_dotenv
import os


# first we need to load gemini api as an open ai

load_dotenv()
key = os.getenv("GEMINI")
#print("Key loaded:", key) 

client =  OpenAI(
    api_key=os.getenv("GEMINI") ,
    base_url= "https://generativelanguage.googleapis.com/v1beta/openai/"
    )

def main():
    prompt = input("> ")
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {"role":"user" , "content":prompt}
        ]
    )
    print(response.choices[0].message.content)
main()

    

