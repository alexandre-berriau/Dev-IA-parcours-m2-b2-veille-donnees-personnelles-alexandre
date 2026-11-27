# Fiche de veille — détection de données personnelles

**Date :** 26/11/2026 · **Requêtes et lieux de recherche :** recherche web « détection PII open source français 2026 », « Presidio GLiNER anonymisation texte ». Puis chiffres repris à la source : API GitHub (`repos/{dépôt}` pour la licence, le dernier push, la dernière release) et API Hugging Face (`api/models/{id}` pour la licence déclarée, `lastModified`, les paramètres, les langues). Recherches Hugging Face sur `pii`, `gliner`, `anonymi`, `deidentif`, triées par téléchargements.

## Solutions recensées (au moins cinq)

| Solution | Approche | Français | Licence (code et modèle) | Dernière mise à jour | Local | Taille | Source et date de consultation |
|---|---|---|---|---|---|---|---|
| Presidio 2.2.366 | Regex + NER branchable + anonymiseur | Selon le NER branché | Code MIT, pas de modèle propre | Release 27/10/2026, push 24/11/2026 | Oui | < 50 Mo hors modèle | [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio), 26/11/2026 |
| GLiNER2 + `fastino/gliner2-privacy-filter-PII-multi` | 42 types PII, sous-ensemble choisi à l'appel | Oui (en, fr, es, de, it, pt, nl) | Apache-2.0 code et modèle | Code 23/11/2026, modèle 28/09/2026 | Oui | 1 228 Mo | [fastino-ai/GLiNER2](https://github.com/fastino-ai/GLiNER2), [carte du modèle](https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi), 26/11/2026 |
| `Anonym-IA/V2-camembert-ner-pii-french` | CamemBERT V2 affiné PII | Oui, français seul | `transformers` Apache-2.0, modèle MIT | 19/01/2026 | Oui | 445 Mo, ou 110 Mo en ONNX int8 | [carte du modèle](https://huggingface.co/Anonym-IA/V2-camembert-ner-pii-french), 26/11/2026 |
| GLiNER v1 + `urchade/gliner_multi_pii-v1` | NER zero-shot, 1re génération | Oui (6 langues) | Apache-2.0 code et modèle | Code 11/11/2026, **modèle 20/04/2024** | Oui | 1 156 Mo | [urchade/GLiNER](https://github.com/urchade/GLiNER), 26/11/2026 |
| spaCy 3.x + `fr_core_news_lg` | NER généraliste (PER, LOC, ORG, MISC) | Oui | Code MIT, **modèle LGPL-LR** | Code 21/11/2026, modèle 10/10/2023 | Oui | 572 Mo | [carte du modèle](https://huggingface.co/spacy/fr_core_news_lg), 26/11/2026 |
| `bardsai/eu-pii-anonimization-multilang` | Token classification, langues UE | Oui, 10 langues et plus | Apache-2.0 | 19/10/2026 | Oui | 1 110 Mo | [carte du modèle](https://huggingface.co/bardsai/eu-pii-anonimization-multilang), 26/11/2026 |
| `iiiorg/piiranha-v1-detect-personal-information` | Token classification multilingue | Oui, parmi d'autres | **CC-BY-NC-ND-4.0** | 01/11/2025 | Oui | 1 113 Mo | [carte du modèle](https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information), 26/11/2026 |
| `Jean-Baptiste/camembert-ner` | NER généraliste français | Oui | MIT | 01/06/2023 | Oui | 440 Mo | [carte du modèle](https://huggingface.co/Jean-Baptiste/camembert-ner), 26/11/2026 |
| scrubadub | Regex et détecteurs écrits à la main | Non, anglais | Apache-2.0 | **01/09/2023** | Oui | < 10 Mo | [LeapBeyond/scrubadub](https://github.com/LeapBeyond/scrubadub), 26/11/2026 |

Deux points relevés au passage :

- Presidio a quitté Microsoft pour `data-privacy-stack` en 2026. `github.com/microsoft/presidio` redirige, licence MIT inchangée, mais les images Docker de l'ancien nom ne sont plus mises à jour.
- GLiNER : code poussé le 11/11/2026, modèle PII v1 figé depuis avril 2024. Code à jour ≠ modèle à jour.

## Fiabilité des sources

**Retenu.** API GitHub et Hugging Face. Licence déclarée, date du dernier commit, paramètres, langues, sans intermédiaire. C'est sur les licences que les autres sources se trompent le plus.

**Retenu avec réserve.** Un banc d'essai indépendant de juin 2026 ([albertsikkema.com](https://www.albertsikkema.com/python/security/privacy/2026/06/01/benchmarking-open-source-pii-detection.html)) et l'article GLiNER2-PII ([arXiv 2605.09973](https://arxiv.org/pdf/2605.09973)). Corpus anglophones, taxonomies différentes de la nôtre. Et les deux se contredisent sur GLiNER v1 contre v2. Ça oriente le choix, ça ne le remplace pas.

**Écarté.** arXiv 2608.02616, qui compare Presidio à l'« OpenAI Privacy Filter » : comparaison publiée par les auteurs de l'outil gagnant, et 1,5 Md de paramètres avec GPU. Écartés aussi les blogs commerciaux arrivés en tête de recherche (hoop.dev, grepture.com, pages traduites automatiquement sur pasqualepillitteri.it) : dates contradictoires sur le transfert de Presidio, tranché sur le dépôt.

Dernier point, dans la [FAQ du projet](https://github.com/data-privacy-stack/presidio/blob/main/docs/faq.md) : Presidio n'est le produit officiel d'aucune entreprise, pas de garantie ni de SLA. À dire à Karim avant de le mettre en production.

## Les trois solutions retenues

Critères, par ordre d'importance :

1. **Le français.** Le flux est francophone. Un modèle anglais rate les prénoms et les formats de téléphone français. Ce seul critère écarte trois candidats.
2. **Couvrir `CHAMBRE` et `RESERVATION`.** 12 des 51 données du jeu, soit 24 %. Aucun modèle PII généraliste ne connaît ces catégories, GLiNER2 compris malgré ses 42 types. Donc regex maison, ou rien.
3. **Licence commerciale et modifiable.** Le client est une entreprise.
4. **Maintenu en 2026.** Un modèle figé depuis trois ans ne recevra pas de correctif.
5. **CPU, modèle sous 1,5 Go.** Rien n'indique un GPU chez le client.

**Presidio, pour le cadre.** Détection et remplacement dans le même outil, et on y branche ses propres reconnaisseurs : `CHAMBRE` et `RESERVATION` = deux regex maison, pas un modèle à réentraîner. Point faible connu, son NER par défaut, donc ne pas rester sur spaCy.

**GLiNER2 privacy filter PII multi, pour la couverture.** 42 types PII reconnus, on choisit à l'appel le sous-ensemble utile, sans réentraînement. Apache-2.0 code et modèle, modèle de septembre 2026, français dans les 7 langues. Sa carte annonce le meilleur F1 au niveau des spans sur le banc d'essai SPY, 0,477, devant OpenAI Privacy Filter et GLiNER v1. Deux réserves : le chiffre vient de l'éditeur du modèle, et aucun des 42 labels ne désigne un numéro de chambre.

**Anonym-IA/V2-camembert-ner-pii-french, pour le français.** Le seul à la fois spécialisé PII et français seul. MIT, 445 Mo, le plus léger des trois, et une variante ONNX int8 si le temps de traitement coince. Deux réserves : affiné sur des documents juridiques d'avocats et d'experts-comptables, pas sur des avis clients ; 1 529 téléchargements, le moins éprouvé du lot. Son F1 de 0,933 est mesuré sur son propre jeu de test, il ne dit rien de nos 60 avis.

Écartés :

- `iiiorg/piiranha-v1` : CC-BY-NC-ND-4.0, usage commercial et dérivés interdits. Éliminatoire pour un client. C'est pourtant le modèle PII le plus téléchargé du lot, 249 618 le mois dernier.
- scrubadub : anglais, dernier commit septembre 2023.
- spaCy `fr_core_news_lg` seul : NER généraliste, ne connaît ni les adresses e-mail ni les téléphones. Modèle LGPL-LR alors que le code est MIT. Garde son intérêt comme moteur derrière Presidio.
- `Jean-Baptiste/camembert-ner` : même limite, et figé depuis juin 2023.
- `bardsai/eu-pii-anonimization-multilang` : crédible et récent, écarté parce que trois suffisent. Premier remplaçant si une des trois cale à l'installation.
- `knowledgator/gliner-pii-large-v1.0`, `gravitee-io/bert-small-pii-detection` : anglais seulement.
- OpenAI Privacy Filter : 1,5 Md de paramètres, GPU requis.

### Ce que le banc d'essai a démenti

Cette fiche a été écrite avant les tests. Deux de ses paris sont tombés.

Le critère 2 est moins discriminant que prévu : GLiNER2 trouve les 8 numéros de chambre avec le label `room number`, qui ne fait pas partie de ses 42 types officiels. Le zero-shot résiduel fonctionne, donc « regex maison ou rien » était faux.

Et le modèle français arrive dernier, à 0,53 de rappel contre 0,94 pour GLiNER2, éliminé par la règle des 0,50 par catégorie. La réserve notée plus haut sur son domaine d'entraînement suffit à l'expliquer. Le résultat et le détail sont dans `notebooks/02_benchmark.ipynb` et `RECOMMANDATION.md`.

## Difficultés d'installation

Trois venv, 2,9 Go, plus 2,3 Go de modèles dans le cache Hugging Face. Compter 5,2 Go sur disque, et une vingtaine de minutes de téléchargement.

Une seule vraie erreur, sur GLiNER2. `pip install gliner2` installe le client d'API et les outils de schéma, pas l'inférence locale : il faut `pip install "gliner2[local]"`, qui tire torch. La carte du modèle sur Hugging Face donne la commande courte, le README du dépôt la bonne. Repéré en lisant le README, devant un venv à 43 Mo qui n'aurait jamais pu charger un modèle.

Deux pièges attendus qui ne se sont pas produits. `sentencepiece` 0.2.3 s'installe en wheel sous Windows, sans compilation. Et le conflit numpy n'a pas eu lieu, parce que les venv des solutions n'installent pas `requirements.txt` : ils n'ont pas besoin de pandas, `solutions/commun.py` lit le CSV avec le module `csv` de la bibliothèque standard. Les trois ont pris numpy 2.4.6 chacun de leur côté.

Rien d'abandonné. Deux avertissements sans conséquence : transformers signale un type d'architecture inattendu en chargeant GLiNER2, et Hugging Face rappelle que les téléchargements non authentifiés sont limités.

Temps de chargement, à ne pas confondre avec le temps de traitement, et à séparer selon que les poids sont déjà en cache. Premier chargement, téléchargement compris : 3,1 s pour Presidio avec son modèle spaCy, 11,8 s pour CamemBERT, 22,3 s pour GLiNER2. Une fois les poids sur disque : 3,3 s, 4,6 s et 8,3 s.
