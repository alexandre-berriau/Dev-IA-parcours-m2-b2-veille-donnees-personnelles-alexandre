"""Commun aux trois solutions : chargement des avis, mesure du temps, ecriture du JSON.

Chaque solution tourne dans son propre venv, donc elle ne peut pas etre appelee depuis
le notebook. Elle ecrit ses detections dans resultats/<nom>.json, que le notebook relit.
"""

import csv
import json
import time
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PASSES = 3


def charger_avis():
    """Les 60 avis, dans l'ordre du CSV."""
    with open(RACINE / "data" / "avis_verifies.csv", encoding="utf-8") as f:
        return [(int(l["avis_id"]), l["texte"]) for l in csv.DictReader(f)]


def mesurer(detecter, textes, passes=PASSES):
    """ms par avis, mediane sur plusieurs passes, apres un appel a blanc."""
    detecter(textes[0])
    releves = []
    for _ in range(passes):
        depart = time.perf_counter()
        for texte in textes:
            detecter(texte)
        releves.append((time.perf_counter() - depart) * 1000 / len(textes))
    return round(sorted(releves)[len(releves) // 2], 1)


def fusionner(detections):
    """Fusionne les spans qui se chevauchent dans une meme categorie.

    Un modele peut sortir le meme nom sous plusieurs etiquettes (person, first_name,
    full_name). Sans fusion, un masquage a tort serait compte plusieurs fois.
    """
    fusionnees = []
    for categorie in sorted({c for _, _, c in detections}):
        spans = sorted((int(d), int(f)) for d, f, c in detections if c == categorie)
        for debut, fin in spans:
            if fusionnees and fusionnees[-1][2] == categorie and debut <= fusionnees[-1][1]:
                fusionnees[-1][1] = max(fusionnees[-1][1], fin)
            else:
                fusionnees.append([debut, fin, categorie])
    return sorted(fusionnees)


def ecrire(nom, modele, detecter, ms_chargement):
    """Lance la detection sur les 60 avis et ecrit resultats/<nom>.json."""
    avis = charger_avis()
    textes = [texte for _, texte in avis]
    ms_par_avis = mesurer(detecter, textes)
    detections = {
        str(aid): fusionner(detecter(texte))
        for aid, texte in avis
    }
    dossier = RACINE / "resultats"
    dossier.mkdir(exist_ok=True)
    contenu = {
        "solution": nom,
        "modele": modele,
        "ms_chargement": round(ms_chargement, 1),
        "ms_par_avis": ms_par_avis,
        "detections": detections,
    }
    (dossier / f"{nom}.json").write_text(
        json.dumps(contenu, indent=1, ensure_ascii=False), encoding="utf-8"
    )
    total = sum(len(v) for v in detections.values())
    print(f"{nom} : {total} detections, {ms_par_avis} ms par avis, "
          f"chargement {round(ms_chargement)} ms")
