# pip install -U mistralai python-dotenv
# .env : MISTRAL_API_KEY=ta_clé
import os
from dotenv import load_dotenv
from mistralai.client import Mistral

load_dotenv()
client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

response = client.beta.conversations.start(
    model="mistral-medium-latest",
    instructions="Réponds en français à partir de la recherche web. "
                 "N'invente rien : signale toute information introuvable.",
    inputs="Résume en 5 lignes l'entreprise CETUP à Saint-Jean-de-Moirans (38).",
    tools=[{"type": "web_search"}],
)

for out in response.outputs:
    if out.type == "message.output":
        if isinstance(out.content, str):
            print(out.content)
        else:  # liste de blocs : texte + références
            print("".join(c.text for c in out.content if c.type == "text"))