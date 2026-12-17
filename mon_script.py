# pip install openai python-dotenv
from datetime import date
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # lit le fichier .env à côté du script

client = OpenAI()

prompt = f"""Nous sommes le {date.today():%d/%m/%Y}.
Fais-moi un résumé des derniers résultats sportifs autour de Voiron (Isère, 38) :
clubs de Voiron et des communes proches (Moirans, Rives, Tullins, Saint-Jean-de-Moirans,
Coublevie, etc.), tous sports confondus (football, rugby, basket, handball, volley, etc.).
Pour chaque sport : club, adversaire, score, date du match et prochain match si connu.
Cite tes sources et dis clairement quand une information est introuvable."""

response = client.responses.create(
    model="gpt-4.1",
    tools=[{"type": "web_search_preview"}],
    input=prompt,
)

print(response.output_text)