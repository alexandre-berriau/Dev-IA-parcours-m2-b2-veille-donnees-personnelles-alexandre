"""CamemBERT V2 affine PII francais, via transformers.

Lancer avec .venv-camembert/Scripts/python.exe solutions/camembert_detect.py
"""

import time

from commun import ecrire

DEPART = time.perf_counter()

from transformers import pipeline

MODELE = "Anonym-IA/V2-camembert-ner-pii-french"

# les 70 etiquettes du modele ramenees aux 7 categories du jeu
CORRESPONDANCE = {
    "NOM_PERSONNE": "NOM",
    "PRENOM_PERSONNE": "NOM",
    "EMAIL": "EMAIL",
    "TELEPHONE": "TELEPHONE",
    "NUMERO_VOIE": "ADRESSE",
    "NOM_VOIE": "ADRESSE",
    "CODE_POSTAL": "ADRESSE",
    "VILLE": "ADRESSE",
    "NUM_DOSSIER": "RESERVATION",
    "NUM_SECURITE_SOCIALE": "IDENTITE",
    "IBAN": "IDENTITE",
    "REF_CADASTRALE": "IDENTITE",
}

NER = pipeline("token-classification", model=MODELE, aggregation_strategy="simple")
MS_CHARGEMENT = (time.perf_counter() - DEPART) * 1000


def detecter(texte):
    """texte -> liste de (debut, fin, categorie)."""
    sorties = NER(texte)
    return [
        (s["start"], s["end"], CORRESPONDANCE.get(s["entity_group"], s["entity_group"]))
        for s in sorties
    ]


if __name__ == "__main__":
    ecrire("camembert", MODELE, detecter, MS_CHARGEMENT)
