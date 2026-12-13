"""
ETAPE 3 : la commande vocale.
Écoute le micro et transforme la voix en texte (nécessite Internet).
"""
import speech_recognition as sr


def ecouter(langue="fr-FR", duree_max=10):
    """
    Retourne :
      - le texte reconnu (str)
      - "" si rien n'a été compris
      - None si le service de reconnaissance est inaccessible (pas d'Internet)
    """
    reconnaisseur = sr.Recognizer()
    with sr.Microphone() as micro:
        reconnaisseur.adjust_for_ambient_noise(micro, duration=0.5)
        try:
            audio = reconnaisseur.listen(micro, timeout=5, phrase_time_limit=duree_max)
        except sr.WaitTimeoutError:
            return ""
    try:
        return reconnaisseur.recognize_google(audio, language=langue)
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return None
