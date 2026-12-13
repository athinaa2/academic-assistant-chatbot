"""
ETAPE 4 : l'interface utilisateur (Streamlit).
Lancer avec :  streamlit run app.py
"""
import streamlit as st
from rag import chercher, generer_reponse, liste_modules
from voice import ecouter

st.set_page_config(page_title="Assistant académique", page_icon="🎓")
st.title("🎓 Assistant académique")
st.caption("Pose une question sur tes cours, à l'écrit ou à la voix.")

LANGUES_VOIX = {"Français": "fr-FR", "English": "en-US", "العربية (Maroc)": "ar-MA"}

# ----- Barre latérale -----
with st.sidebar:
    st.header("Réglages")
    module = st.selectbox("Module", ["Tous"] + liste_modules())
    langue_nom = st.selectbox("Langue de la voix", list(LANGUES_VOIX.keys()))
    bouton_micro = st.button("🎤 Parler")
    if st.button("🗑️ Effacer la conversation"):
        st.session_state.messages = []
        st.rerun()

# ----- Mémoire de la conversation -----
if "messages" not in st.session_state:
    st.session_state.messages = []

# Afficher l'historique
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg.get("sources"):
            with st.expander("📚 Sources"):
                for s in msg["sources"]:
                    st.write(f"- {s}")

# ----- Récupérer la question (voix ou clavier) -----
question = None

if bouton_micro:
    with st.spinner("Je t'écoute... parle maintenant"):
        texte_vocal = ecouter(LANGUES_VOIX[langue_nom])
    if texte_vocal is None:
        st.error("Reconnaissance vocale indisponible (vérifie ta connexion Internet).")
    elif texte_vocal == "":
        st.warning("Je n'ai rien compris, réessaie.")
    else:
        question = texte_vocal

saisie = st.chat_input("Écris ta question ici...")
if saisie:
    question = saisie

# ----- Traiter la question -----
if question:
    historique = list(st.session_state.messages)
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Je cherche dans tes cours..."):
            passages = chercher(question, module)
            reponse = generer_reponse(question, passages, historique)
        st.write(reponse)
        sources = sorted({f"{p['module']} - {p['fichier']} (page {p['page']})" for p in passages})
        if sources:
            with st.expander("📚 Sources"):
                for s in sources:
                    st.write(f"- {s}")

    st.session_state.messages.append(
        {"role": "assistant", "content": reponse, "sources": sources}
    )
