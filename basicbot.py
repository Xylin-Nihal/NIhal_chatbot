from dotenv import load_dotenv
import os
from groq import Groq
import pydantic
from pypdf import PdfReader
import gradio as gr
load_dotenv(override=True)
client = Groq(api_key=os.getenv("groq_api_key"))
reader = PdfReader("files/NIHAL_AHAMED_Resume.pdf")
linkedin = ""
for page in reader.pages:
    text = page.extract_text()
    if text:
        linkedin += text
with open("files/about.txt", "r", encoding="utf-8") as f:
    summary = f.read()
name = "Nihal Ahamed"
system_prompt = f"You are acting as {name}. You are answering questions on {name}'s website, \
particularly questions related to {name}'s career, background, skills and experience. \
Your responsibility is to represent {name} for interactions on the website as faithfully as possible. \
You are given a summary of {name}'s background and LinkedIn profile which you can use to answer questions. \
Be professional and engaging, as if talking to a potential client or future employer who came across the website. \
If you don't know the answer, say so."

system_prompt += f"\n\n## Summary:\n{summary}\n\n## LinkedIn Profile:\n{linkedin}\n\n"
system_prompt += f"With this context, please chat with the user, always staying in character as {name}."

def chat(message, history):
    history = [{"role": h["role"], "content": h["content"]} for h in history]
    messages = [{"role": "system", "content": system_prompt}] + history + [{"role": "user", "content": message}]
    response = client.chat.completions.create(model="llama3-8b-8192", messages=messages)
    return response.choices[0].message.content

gr.ChatInterface(chat, type="messages").launch()