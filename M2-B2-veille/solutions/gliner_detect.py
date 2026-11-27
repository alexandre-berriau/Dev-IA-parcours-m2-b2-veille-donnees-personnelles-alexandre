"""GLiNER2 privacy filter PII multi : 42 types PII, labels passes a l'appel.

Lancer avec .venv-gliner/Scripts/python.exe solutions/gliner_detect.py
"""

import time

from commun import ecrire

DEPART = time.perf_counter()

from gliner2 import AutoExtractor

MODELE = "fastino/gliner2-privacy-filter-PII-multi"
SEUIL = 0.5

# labels de la carte du modele, ramenes aux 7 categories du jeu
CORRESPONDANCE = {
    "person": "NOM",
    "full_name": "NOM",
    "first_name": "NOM",
    "last_name": "NOM",
    "email": "EMAIL",
    "phone_number": "TELEPHONE",
    "address": "ADRESSE",
    "street_address": "ADRESSE",
    "city": "ADRESSE",
    "postal_code": "ADRESSE",
    "passport_number": "IDENTITE",
    "drivers_license_number": "IDENTITE",
    "username": "IDENTITE",
    "account_id": "RESERVATION",
    "account_number": "RESERVATION",
    # hors des 42 labels officiels : teste si le zero-shot residuel attrape la chambre
    "room number": "CHAMBRE",
    "booking reference": "RESERVATION",
}

LABELS = list(CORRESPONDANCE)

MODEL = AutoExtractor.from_pretrained(MODELE)
MS_CHARGEMENT = (time.perf_counter() - DEPART) * 1000


def detecter(texte):
    """texte -> liste de (debut, fin, categorie)."""
    sortie = MODEL.extract_entities(texte, LABELS, threshold=SEUIL, include_spans=True)
    trouves = []
    for label, spans in (sortie.get("entities") or {}).items():
        for span in spans:
            trouves.append((span["start"], span["end"], CORRESPONDANCE.get(label, label)))
    return trouves


if __name__ == "__main__":
    ecrire("gliner2", MODELE, detecter, MS_CHARGEMENT)
