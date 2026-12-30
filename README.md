Vesper

AI asistent na písanie, učenie a programovanie. Postavený v Pythone (Streamlit) nad Gemini API.

Vyskúšať: https://quillo-ai.streamlit.app

Čo vie
Rozhovory s AI v jazyku, v ktorom píšeš
Prílohy (PDF, dokumenty, obrázky) a otázky k nim
Generovanie obrázkov (vyžaduje platené Gemini API)
Knižnica promptov, pamäť a správa rozhovorov
Voliteľné prihlásenie cez Auth0
Spätná väzba odosielaná e-mailom
Spustenie na vlastnom počítači
bash
pip install -r requirements.txt
streamlit run app_public.py
Nastavenie

Vytvor súbor .streamlit/secrets.toml. Nikdy ho nenahrávaj na GitHub (pridaj ho do .gitignore).

toml
GEMINI_API_KEY = "..."

# ukladanie chatov (bez toho sa použije lokálny SQLite súbor)
DATABASE_URL = "postgresql://..."

# spätná väzba e-mailom (voliteľné)
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = "587"
SMTP_USER = "..."
SMTP_PASS = "..."

# prihlásenie (voliteľné), musí byť na konci súboru
[auth]
redirect_uri = "http://localhost:8501/oauth2callback"
cookie_secret = "dlhy_nahodny_text"
client_id = "..."
client_secret = "..."
server_metadata_url = "https://TVOJA-DOMENA.auth0.com/.well-known/openid-configuration"

Pre prihlásenie pridaj rovnakú redirect_uri do Allowed Callback URLs v Auth0.

Testy
bash
python -m unittest discover tests
Bezpečnosť
Spúšťanie Python kódu je na serveri vypnuté. Premennú VESPER_ALLOW_PY_EXEC=1 nastav iba na vlastnom počítači.
Odkaz s ?ws=... dáva prístup k anonymným rozhovorom, nezdieľaj ho.
AI sa môže mýliť, dôležité informácie si over.
