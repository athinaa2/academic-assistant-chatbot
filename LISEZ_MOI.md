# Chatbot d'assistance académique (RAG + voix)

## Installation
1. Installer Python 3.10 ou 3.11.
2. Dans le dossier du projet : `pip install -r requirements.txt`
   (si PyAudio échoue sous Windows : `pip install pipwin` puis `pipwin install pyaudio`)
3. Créer une clé gratuite sur https://aistudio.google.com/apikey
   puis la coller dans le fichier `.env` : GEMINI_API_KEY=ta_cle

## Utilisation
1. Mettre les PDF dans `cours/NomDuModule/`
2. Construire la base : `python ingestion.py`
3. Lancer : `streamlit run app.py`

## Autres choix d'IA
Dans rag.py, FOURNISSEUR peut valoir "gemini", "ollama" ou "api".
