import gradio as gr
import requests
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "YOUR_API_KEY")

def get_recipe(food_name):

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-oss-120b",
        "messages": [
            {
                "role": "system",
                "content": "You are a professional chef. Give step-by-step recipe with ingredients and instructions."
            },
            {
                "role": "user",
                "content": f"Give a detailed recipe for {food_name}"
            }
        ],
        "temperature": 0.7
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code != 200:
        return response.text

    data = response.json()
    return data["choices"][0]["message"]["content"]


interface = gr.Interface(
    fn=get_recipe,
    inputs=gr.Textbox(label="Enter Food Name"),
    outputs=gr.Textbox(label="Recipe"),
    title="AI Recipe Generator"
)

interface.launch()