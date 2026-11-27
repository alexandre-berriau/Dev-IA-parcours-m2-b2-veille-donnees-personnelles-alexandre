"""Presidio : reconnaisseurs integres, NER spacy francais, et trois regex maison.

Lancer avec .venv-presidio/Scripts/python.exe solutions/presidio_detect.py
"""

import time

from commun import ecrire

DEPART = time.perf_counter()

from presidio_analyzer import AnalyzerEngine, Pattern, PatternRecognizer
from presidio_analyzer.nlp_engine import NlpEngineProvider

MODELE = "fr_core_news_lg"

CONFIG = {
    "nlp_engine_name": "spacy",
    "models": [{"lang_code": "fr", "model_name": MODELE}],
}

# les types Presidio ramenes aux 7 categories du jeu
CORRESPONDANCE = {
    "PERSON": "NOM",
    "EMAIL_ADDRESS": "EMAIL",
    "PHONE_NUMBER": "TELEPHONE",
    "LOCATION": "ADRESSE",
    "IBAN_CODE": "IDENTITE",
    "US_PASSPORT": "IDENTITE",
}

# regex metier : aucun modele PII ne connait le numero de chambre ni le dossier
MAISON = [
    PatternRecognizer(
        "CHAMBRE",
        patterns=[
            Pattern("numero apres chambre", r"(?i)(?<=chambre )\d{1,4}[A-Za-z]?", 0.8),
            Pattern("numero apres suite", r"(?i)(?<=suite )\d{1,4}[A-Za-z]?", 0.8),
        ],
        supported_language="fr",
    ),
    PatternRecognizer(
        "RESERVATION",
        patterns=[Pattern("prefixe a trois lettres", r"\b[A-Z]{3}-\d{4,6}\b", 0.8)],
        supported_language="fr",
    ),
    PatternRecognizer(
        "IDENTITE",
        patterns=[
            Pattern("passeport", r"\b\d{2}[A-Z]{2}\d{5}\b", 0.7),
            Pattern("plaque", r"\b[A-Z]{2}-\d{3}-[A-Z]{2}\b", 0.7),
            Pattern("pseudonyme", r"@[\w.]{3,}", 0.6),
        ],
        supported_language="fr",
    ),
]


def construire():
    """Analyseur francais, reconnaisseurs maison ajoutes au registre."""
    moteur = NlpEngineProvider(nlp_configuration=CONFIG).create_engine()
    analyseur = AnalyzerEngine(nlp_engine=moteur, supported_languages=["fr"])
    for reconnaisseur in MAISON:
        analyseur.registry.add_recognizer(reconnaisseur)
    return analyseur


ANALYSEUR = construire()
MS_CHARGEMENT = (time.perf_counter() - DEPART) * 1000


def detecter(texte):
    """texte -> liste de (debut, fin, categorie)."""
    sorties = ANALYSEUR.analyze(text=texte, language="fr")
    return [
        (r.start, r.end, CORRESPONDANCE.get(r.entity_type, r.entity_type))
        for r in sorties
    ]


if __name__ == "__main__":
    ecrire("presidio", MODELE, detecter, MS_CHARGEMENT)
