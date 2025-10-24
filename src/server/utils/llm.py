import os
import requests
from dotenv import load_dotenv

from utils.store import Store

load_dotenv()


class LLM:
    GROK_API_URL = "https://api.grok.x.ai/v1/chat/completions"  # Replace with actual endpoint if different
    GROK_API_KEY = os.getenv("GROK_API_KEY")

    EXPRESSIVE_PROMPT = (
        "You are meant to convert text from English to ASL Gloss grammar. "
        "Do not change meaning or move periods. I will send you a phrase, please rephrase it "
        "to follow ASL grammar order: object, then subject, then verb. Remove words like IS and ARE that are not present in ASL. "
        "Replace I with ME. Do not add classifiers. Everything should be English text. Please output nothing but the rephrased phrase."
    )

    @staticmethod
    def gloss(transcription):
        raw_transcription = " ".join(transcription)
        headers = {
            "Authorization": f"Bearer {LLM.GROK_API_KEY}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "grok-1",  # Replace with actual Grok model name if different
            "messages": [
                {"role": "system", "content": LLM.EXPRESSIVE_PROMPT},
                {"role": "user", "content": raw_transcription}
            ]
        }
        response = requests.post(LLM.GROK_API_URL, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        # Adjust the following line based on Grok's actual response structure
        glossed = result["choices"][0]["message"]["content"].strip()
        print(glossed)
        return glossed.split()
