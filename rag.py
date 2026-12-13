"""
ETAPE 2 : la logique IA.
- chercher()          : retrouve les passages de cours les plus proches de la question
- generer_reponse()   : demande au LLM de répondre à partir de ces passages
"""
import os
import chromadb
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()  # lit la clé dans le fichier .env

DOSSIER_DB = "base_vectorielle"
NOM_COLLECTION = "cours"
MODELE_EMBEDDING = "paraphrase-multilingual-MiniLM-L12-v2"
SEUIL_DISTANCE = 0.8   # plus la distance est petite, plus le passage est proche (à ajuster)

# --- Choix du LLM : "gemini" (gratuit, en ligne), "ollama" (local) ou "api" (Claude) ---
FOURNISSEUR = "gemini"
MODELE_GEMINI = "gemini-3.8-flash"   # si erreur 404 : copie le nom exact depuis Google AI Studio
MODELE_OLLAMA = "qwen2.5:3b"
MODELE_API = "claude-haiku-5-5"

modele_embedding = SentenceTransformer(MODELE_EMBEDDING)
client_db = chromadb.PersistentClient(path=DOSSIER_DB)
collection = client_db.get_collection(NOM_COLLECTION)

CONSIGNE = (
    "Tu es un assistant académique pour les étudiants. "
    "Réponds UNIQUEMENT à partir des extraits de cours fournis. "
    "Explique simplement, étape par étape. "
    "Si la réponse n'est pas dans les extraits, dis clairement que tu ne la trouves pas "
    "dans les cours. Réponds dans la langue de la question."
)


def liste_modules():
    """Retourne la liste des modules présents dans la base."""
    donnees = collection.get(include=["metadatas"])
    return sorted({m["module"] for m in donnees["metadatas"]})


def chercher(question, module=None, k=4):
    """Retourne les k passages les plus proches de la question."""
    vecteur = modele_embedding.encode([question]).tolist()
    filtre = {"module": module} if module and module != "Tous" else None
    resultat = collection.query(query_embeddings=vecteur, n_results=k, where=filtre)

    passages = []
    for texte, meta, distance in zip(
        resultat["documents"][0], resultat["metadatas"][0], resultat["distances"][0]
    ):
        if distance <= SEUIL_DISTANCE:
            passages.append({"texte": texte, **meta, "distance": distance})
    return passages


def _construire_messages(question, passages, historique):
    contexte = "\n\n".join(
        f"[{p['module']} - {p['fichier']} - page {p['page']}]\n{p['texte']}"
        for p in passages
    )
    messages = []
    for m in historique[-4:]:          # on garde les 4 derniers messages
        messages.append({"role": m["role"], "content": m["content"]})
    messages.append(
        {
            "role": "user",
            "content": f"EXTRAITS DE COURS :\n{contexte}\n\nQUESTION : {question}",
        }
    )
    return messages


def generer_reponse(question, passages, historique=()):
    """Génère la réponse finale à partir des passages trouvés."""
    if not passages:
        return "Je ne trouve rien sur ce sujet dans les cours. Essaie de reformuler ta question."

    messages = _construire_messages(question, passages, list(historique))

    if FOURNISSEUR == "gemini":
        from google import genai
        from google.genai import types
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        contenu = [
            types.Content(
                role="model" if m["role"] == "assistant" else "user",
                parts=[types.Part(text=m["content"])],
            )
            for m in messages
        ]
        reponse = client.models.generate_content(
            model=MODELE_GEMINI,
            contents=contenu,
            config=types.GenerateContentConfig(system_instruction=CONSIGNE),
        )
        return reponse.text

    if FOURNISSEUR == "ollama":
        import ollama
        reponse = ollama.chat(
            model=MODELE_OLLAMA,
            messages=[{"role": "system", "content": CONSIGNE}] + messages,
        )
        return reponse["message"]["content"]

    # FOURNISSEUR == "api"
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    reponse = client.messages.create(
        model=MODELE_API,
        max_tokens=1000,
        system=CONSIGNE,
        messages=messages,
    )
    return reponse.content[0].text
