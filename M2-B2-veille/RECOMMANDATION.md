# Recommandation

**Pour :** Karim · **Auteur :** Alexandre · **Date :** 26/11/2026 · **Mesures :** `notebooks/02_benchmark.ipynb`, 60 avis, 51 données relevées à la main

## Solution retenue, en une phrase

Presidio comme cadre, avec GLiNER2 branché en détecteur à côté de ses trois regex maison : les deux ensemble trouvent les 51 données de l'échantillon, là où la meilleure des deux seule en laisse passer trois.

## Résultats comparés

| | Point de comparaison | Presidio | GLiNER2 | CamemBERT FR | **Retenu : Presidio + GLiNER2** |
|---|---|---|---|---|---|
| Rappel global | 0,06 | 0,78 | 0,94 | 0,53 | **1,00** |
| Catégorie la moins bien couverte | 6 catégories à 0,00 | CHAMBRE 0,62 | IDENTITE 0,67 | ADRESSE et RESERVATION 0,00 | **la plus basse est à 1,00** |
| Masquages à tort | 0 | 10 | 8 | 2 | 15 |
| Temps par avis | 0,0 ms | 3,9 ms | 80,1 ms | 18,4 ms | 84,0 ms |
| Installation et licence | fourni | MIT, venv de 949 Mo, 3,3 s au chargement | Apache-2.0 code et modèle, 962 Mo, 8,3 s, piège du paquet `[local]` | MIT, 947 Mo, 4,6 s | les deux venv, 1,9 Go, 11,6 s au chargement |

Part du texte masquée : 18,1 % de données réelles dans le jeu, 16,6 % pour Presidio, 20,3 % pour GLiNER2, 22,9 % pour les deux ensemble. Le protocole refusait au-delà de 36 %.

CamemBERT PII français est écarté : le protocole élimine toute solution dont une catégorie passe sous 0,50, et il en a quatre. Il est affiné sur des documents juridiques, pas sur des avis de clients.

## Ce qu'elle ne couvre pas, et comment compléter

**Les données de santé.** Elles ne sont pas annotées dans l'échantillon, donc aucune solution ne les masque et aucun score ne les pénalise. « Je suis diabétique » et « allergique aux arachides » sortent intacts. C'est le manque le plus grave, et il est invisible dans le tableau ci-dessus. À compléter en ajoutant la catégorie au détecteur, ou en écartant du flux les avis qui en contiennent.

**Ce que le masquage laisse passer par construction.** Les dates de séjour, et les fonctions : « la femme de chambre », « le concierge », « le directeur » désignent une personne unique dans un hôtel donné. À compléter en retirant les dates avant stockage et en traitant les fonctions comme des identifiants côté employés.

**Les 15 masquages à tort.** Cinq sont le nom de l'établissement ou une voie du quartier : « Hôtel », « hôtel Escale Atlantique Océan », « Escale Atlantique Océan », « place Victor-Hugo », « rue Saint-Martin ». Une liste blanche les supprime. Les dix autres resteront, puisqu'il faut le contexte pour trancher : des mots courants pris pour des noms (« Bravo », « Pierre de taille », « responsable », « enfants », « Voisins », « Livraison », « Aurore », « Marcel »), une note prise pour une date (« 10/10 ») et une abréviation d'heure (« h. »).

**La relecture.** 22,9 % du texte masqué pour 18,1 % de données réelles : la marge justifie une revue humaine par sondage au démarrage, puis à intervalle régulier.

## Anonyme ou pseudonymisé ?

Pseudonymisé. Les trois critères de la CNIL restent satisfaits après masquage, le détail est dans la conclusion du notebook.

- **Individualisation** : la fonction suffit. « [NOM], la femme de chambre » désigne une personne et une seule dans un établissement donné.
- **Corrélation** : « séjour du 3 au 5 mai » plus le registre de réservation donne le nom en une requête.
- **Inférence** : les données de santé survivent au masquage, attachées à un séjour daté.

Conséquence pratique : le flux masqué reste une donnée personnelle. Base légale, durée de conservation et absence de diffusion restent exigibles, exactement comme sur les avis bruts.

## Ce qu'il faut conserver, combien de temps, et ce qu'il ne faut pas conserver

**Conserver** : le texte masqué, la catégorie de motif, l'établissement, et la date du séjour arrondie au mois.

**Ne pas conserver** : l'avis brut une fois le masquage validé, et surtout pas la table de correspondance entre étiquette et valeur d'origine. Garder cette table rendrait la pseudonymisation réversible d'un côté, et la rendrait elle-même un fichier de données personnelles à protéger de l'autre.

**Durée proposée** : 13 mois glissants, pour couvrir une saison complète et la comparaison d'une année sur l'autre, puis agrégation en statistiques sans texte. C'est une proposition, pas une règle : la fiche réglementaire pose le principe de limitation de conservation sans fixer de durée pour cet usage, donc la DPO tranche.

**L'avis brut** : le temps du traitement, pas de stockage. Si une relecture humaine est mise en place, une fenêtre courte et tracée, avec la liste des personnes qui y accèdent.

## Limites de ce benchmark

*60 avis fictifs : que peut-on, ou non, en conclure ?*

Le jeu est petit : 51 données, 3 112 caractères. ADRESSE n'a que 2 cas, donc son 1,00 ne vaut rien. Une seule donnée ratée fait bouger un rappel de catégorie de 4 points sur NOM, qui en compte 24, et de 50 points sur ADRESSE.

Les pièges sont construits exprès, prénoms qui sont aussi des mots courants, nombres écrits en lettres, e-mail obfusqué. C'est utile pour comprendre les types d'erreur, ça ne dit rien de leur fréquence dans le flux réel.

Les regex de Presidio ont été écrites en voyant l'échantillon, donc son score est optimiste. Et la convention de recouvrement est indulgente : Presidio est crédité de 4 EMAIL sur 4 alors qu'il laisse `marie.leroy` en clair.

Les temps sont mesurés sur CPU, sur des textes de 52 caractères en moyenne, trois passes et médiane. Sur des avis longs, le classement par temps peut changer, puisque le coût fixe par appel domine ici.

Ce qu'on peut en conclure : l'ordre des solutions est net, 48 données trouvées sur 51 contre 40 et 27, et l'écart ne tient pas à un ou deux cas particuliers. La complémentarité entre les règles et le modèle est démontrée, puisque leurs oublis ne se recoupent pas. Ce qu'on ne peut pas : annoncer un taux de fuite attendu en production.
