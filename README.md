# 🎓 Assistant académique IA (RAG + commande vocale)

Chatbot d'assistance académique qui répond aux questions des étudiants **à partir de leurs propres cours (PDF)**, à l'écrit ou à la voix.

Au lieu de répondre avec des connaissances générales, le chatbot **retrouve d'abord les passages pertinents des cours**, puis demande à un modèle d'IA de rédiger une réponse **uniquement à partir de ces passages**. Les sources (module, fichier, page) sont affichées sous chaque réponse.

---

## ✨ Fonctionnalités

- 📚 **Base documentaire personnalisée** : les cours PDF sont lus, découpés et indexés automatiquement.
- 🔎 **Recherche sémantique** : la recherche se fait sur le *sens* de la question, pas sur des mots-clés exacts.
- 🧠 **Réponses ciblées (RAG)** : l'IA répond à partir des extraits de cours trouvés.
- 🗂️ **Filtre par module** : possibilité de limiter la recherche à un seul module.
- 📎 **Sources citées** : module, fichier et numéro de page pour chaque réponse.
- 🎤 **Commande vocale** : question posée au microphone, en français, anglais ou arabe.
- 💬 **Mémoire de conversation** : les derniers messages sont pris en compte pour les questions de suivi.
- 🌍 **Multilingue** : le modèle d'embedding comprend le français, l'anglais et l'arabe.

---

## 🏗️ Architecture

```
Étudiant (texte ou voix)
        │
        ▼
 Interface Streamlit ──► voix → texte (SpeechRecognition)
        │
        ▼
 Question → embedding (sentence-transformers)
        │
        ▼
 Recherche des 4 passages les plus proches (ChromaDB, similarité cosinus)
        │
        ▼
 Passages + question + historique → LLM (Google Gemini)
        │
        ▼
 Réponse + sources affichées
```

---

## 🧰 Technologies

| Partie | Outil |
|---|---|
| Interface | Streamlit |
| Lecture des PDF | pypdf |
| Embeddings | sentence-transformers (`paraphrase-multilingual-MiniLM-L12-v2`) |
| Base vectorielle | ChromaDB |
| Modèle de langage | Google Gemini (`google-genai`) |
| Reconnaissance vocale | SpeechRecognition + PyAudio |
| Configuration | python-dotenv |

---

## 📁 Structure du projet

```
chatbot_academique/
├── app.py              # Interface utilisateur (Streamlit)
├── rag.py              # Recherche + génération de la réponse
├── ingestion.py        # Construction de la base documentaire
├── voice.py            # Commande vocale (micro → texte)
├── requirements.txt    # Bibliothèques à installer
├── .env                # Clé API (non publiée)
└── cours/              # Tes PDF, un sous-dossier par module
    ├── Python/
    └── UML/
```

---

## 🚀 Installation

### 1. Prérequis
- Python 3.10 ou 3.11
- Un micro (pour la commande vocale)
- Une clé API Gemini gratuite : https://aistudio.google.com/apikey

### 2. Installer les bibliothèques
```bash
git clone https://github.com/<ton-pseudo>/<nom-du-depot>.git
cd <nom-du-depot>
pip install -r requirements.txt
```
> Sous Windows, si l'installation de PyAudio échoue : `pip install pipwin` puis `pipwin install pyaudio`.

### 3. Configurer la clé API
Crée un fichier `.env` à la racine du projet :
```
GEMINI_API_KEY=ta_cle_ici
```
⚠️ Ne publie jamais ce fichier (il est déjà dans le `.gitignore`).

### 4. Ajouter tes cours
Place tes PDF dans `cours/`, **un sous-dossier par module** :
```
cours/Python/cours1.pdf
cours/UML/chapitre1.pdf
```
Le nom du sous-dossier devient le nom du module dans l'interface.

### 5. Construire la base documentaire
```bash
python ingestion.py
```
À refaire à chaque ajout de cours.

### 6. Lancer le chatbot
```bash
streamlit run app.py
```

---

## ⚙️ Paramètres modifiables

| Paramètre | Fichier | Rôle |
|---|---|---|
| `TAILLE_MORCEAU` / `CHEVAUCHEMENT` | `ingestion.py` | Taille des morceaux de cours et recouvrement |
| `SEUIL_DISTANCE` | `rag.py` | Seuil de pertinence des passages (plus petit = plus strict) |
| `FOURNISSEUR` | `rag.py` | `"gemini"`, `"ollama"` (local) ou `"api"` (Claude) |
| `MODELE_GEMINI` | `rag.py` | Nom du modèle Gemini utilisé |

---

## ⚠️ Limites actuelles

- Les **PDF scannés** (images) ne sont pas lus : il faudrait ajouter de l'OCR.
- La **commande vocale** et le modèle Gemini nécessitent une connexion Internet.
- Le niveau gratuit de Gemini a des **limites de requêtes** par minute et par jour.
- Comme tout modèle de langage, l'IA peut parfois se tromper : vérifier avec le cours reste important.

---

## 🔮 Améliorations possibles

- OCR pour les PDF scannés
- Reconnaissance vocale hors ligne (Whisper)
- Réponse lue à voix haute (synthèse vocale)
- Ajout de PDF directement depuis l'interface
- Évaluation de la qualité des réponses sur un jeu de questions-test

---

## 👤 Auteur

Projet réalisé dans le cadre de ma Licence Ingénierie des données (FST Tanger).
GitHub : [@Athinaa2](https://github.com/Athinaa2)
