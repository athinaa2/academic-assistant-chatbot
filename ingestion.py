"""
ETAPE 1 : construire la base documentaire.
Lit tous les PDF du dossier 'cours', les découpe en morceaux,
transforme chaque morceau en nombres (embedding) et les range dans ChromaDB.

Organisation attendue :
cours/
   Python/      cours1.pdf, cours2.pdf
   UML/         chapitre1.pdf
   ...
Le nom du sous-dossier = le nom du module.
"""
import os
import chromadb
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

DOSSIER_COURS = "cours"
DOSSIER_DB = "base_vectorielle"
NOM_COLLECTION = "cours"
MODELE_EMBEDDING = "paraphrase-multilingual-MiniLM-L12-v2"  # comprend FR / EN / AR
TAILLE_MORCEAU = 800      # nombre de caractères par morceau
CHEVAUCHEMENT = 150       # on répète un peu de texte entre 2 morceaux


def lire_pdf(chemin):
    """Retourne une liste de (numéro_page, texte)."""
    lecteur = PdfReader(chemin)
    pages = []
    for numero, page in enumerate(lecteur.pages, start=1):
        texte = page.extract_text() or ""
        if texte.strip():
            pages.append((numero, texte))
    return pages


def decouper(texte, taille=TAILLE_MORCEAU, chevauchement=CHEVAUCHEMENT):
    """Coupe un long texte en petits morceaux qui se chevauchent."""
    morceaux = []
    debut = 0
    while debut < len(texte):
        fin = debut + taille
        morceaux.append(texte[debut:fin])
        if fin >= len(texte):
            break
        debut = fin - chevauchement
    return morceaux


def construire_base():
    print("Chargement du modèle d'embedding (1er lancement = téléchargement)...")
    modele = SentenceTransformer(MODELE_EMBEDDING)

    client = chromadb.PersistentClient(path=DOSSIER_DB)
    # On repart de zéro à chaque ingestion
    try:
        client.delete_collection(NOM_COLLECTION)
    except Exception:
        pass
    collection = client.create_collection(
        NOM_COLLECTION, metadata={"hnsw:space": "cosine"}
    )

    textes, metadonnees, identifiants = [], [], []

    for racine, _, fichiers in os.walk(DOSSIER_COURS):
        for nom_fichier in fichiers:
            if not nom_fichier.lower().endswith(".pdf"):
                continue
            chemin = os.path.join(racine, nom_fichier)
            module = os.path.basename(racine)
            if racine == DOSSIER_COURS:
                module = "General"
            print(f"Lecture : {chemin}")

            for numero_page, texte_page in lire_pdf(chemin):
                for i, morceau in enumerate(decouper(texte_page)):
                    textes.append(morceau)
                    metadonnees.append(
                        {"module": module, "fichier": nom_fichier, "page": numero_page}
                    )
                    identifiants.append(f"{module}_{nom_fichier}_p{numero_page}_{i}")

    if not textes:
        print("Aucun PDF trouvé dans le dossier 'cours'.")
        return

    print(f"{len(textes)} morceaux trouvés. Calcul des embeddings...")
    embeddings = modele.encode(textes, show_progress_bar=True).tolist()

    # On ajoute par paquets pour ne pas surcharger la mémoire
    for debut in range(0, len(textes), 500):
        fin = debut + 500
        collection.add(
            ids=identifiants[debut:fin],
            documents=textes[debut:fin],
            embeddings=embeddings[debut:fin],
            metadatas=metadonnees[debut:fin],
        )
    print("Base documentaire prête !")


if __name__ == "__main__":
    construire_base()
