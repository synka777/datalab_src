# Données fictives OMP — jeu de ~5 M de lignes pour la certification Data Engineer

Toutes les données sont **inventées** : clients, affrétés, conducteurs, immatriculations, SIREN/IBAN, montants, indice gazole et budgets. Seules ces informations sont réelles :

- la **structure** des tables utilisées (exportée d'Oracle : `metadata/OMP_columns.csv` et `OMP_keys.csv`) ;
- les **villes et codes postaux**, qui sont des données publiques.

## Périmètre : 12 tables sur 35

| Type | Tables |
|---|---|
| Référentiels | ACTI, AGEN, CLTS, PROD, PRST |
| Faits | ORTR, OTTP, VOYA, SEQC, TAXE, TAXD, OTSU |

S'y ajoute VOYA_PB (problèmes de voyage), servie par l'API.

Des colonnes renvoient à des tables non générées (`TRAC`, `REMQ`, `AFFRETE`, `TITR`, `CDTVA`, `ID_MTFA`, `LSTV_*`) : leurs codes sont conservés, sans table de libellés. Les identifiants de liste utiles :

- `OTTP.LSTV_STATUT_OTTP` : 100 CREE, 101 PLANIF, 102 ENCOURS, 103 LIVRE, 104 CLOT, 105 ANNUL ;
- `VOYA_PB.LSTV_VOYA_PB` : 106 RETARD, 107 PANNE, 108 ACCES, 109 REFUS, 110 DOC, 111 QTE.

## Lancer la génération

```bash
pip install openpyxl
python3 generate.py                                   # ~5 M de lignes, environ 7 min 30 sur 2 cœurs (1,6 Go sur disque)
python3 generate.py --orders 115 --error-rate 0.05    # environ 1 M : moins de volume, plus d'erreurs
python3 generate.py --start 2024-01-01 --end 2025-12-31 --seed 7 --out ./autre_jeu
```

Avec la même `--seed`, le script produit exactement les mêmes données.

## Ce qui est simulé

- **Période** : du 01/01/2023 au 30/11/2026, avec une activité continue.
- **Saisonnalité** :
  - creux en août (×0,6) et pendant la trêve de Noël (×0,12) ;
  - jours fériés français, samedis réduits, dimanches quasi vides ;
  - pics au printemps et à l'automne ;
  - croissance de +4 % par an.
- **Cycle de vie d'une commande** : création, réalisation, puis facturation client en fin de mois.
- **Extractions mensuelles** (comme le flux du middleware) : chaque fichier ne contient que les lignes **nouvelles ou modifiées** du mois.
  - Une commande peut donc réapparaître le mois suivant avec la même clé et un statut à jour (ex. `ETATF` P → F, `FAC`/`TAXE` renseignés). C'est le cas du **MERGE**.
  - Une commande annulée disparaît d'ORTR et arrive dans **OTSU** : c'est une suppression à détecter.
- **Référentiels** : un fichier `_INIT_` (photo complète au départ), puis un **delta mensuel**. Les deltas contiennent les nouveaux clients et agents, les départs de conducteurs, les déménagements, les changements de commercial, les éléments passés inactifs… C'est la matière pour les **SCD** (C17).
- **Évolution de schéma** (C16) : à partir de 2026-03, nouvelle colonne `CO2_REEL_KG` dans VOYA.

## Arborescence de `output/`

| Dossier | Source simulée | Format |
|---|---|---|
| `oracle_omp/<TABLE>/<TABLE>_AAAAMM.csv` | Extraction base Oracle OMP (12 tables) | CSV `;` UTF-8, dates ISO |
| `api/voya_pb/AAAA/MM/page_NNN.json` | API REST, endpoint `GET /voya_pb` paginé (problèmes voyage) | JSON, clés en minuscules, dates ISO 8601 avec heure |
| `api/indice_gazole/indice_gazole.json` | API REST, endpoint `GET /indice_gazole` (indice mensuel) | JSON, `periode` en `AAAA-MM`, `valeur` numérique |
| `excel/REF_AGENCES.xlsx`, `excel/BUDGET_CA_AAAA.xlsx` | Fichiers métier | Excel. Budget en **k€**, mois en **colonnes**, titre sur 3 lignes, formules |
| `_verite_terrain/` | **À NE PAS INGÉRER** : réponses attendues | CSV |

Le jeu couvre **3 sources de types différents** :

1. **Base de données** : les extractions Oracle OMP (les CSV de `oracle_omp/` servent à remplir la base reproduite, interrogée ensuite en SQL).
2. **API REST** : deux endpoints, `voya_pb` et `indice_gazole`.
3. **Fichier de données** : les classeurs Excel métier (agences, budget).

L'indice gazole était auparavant publié sur une page web à scraper. Il est désormais servi par l'API, avec les mêmes valeurs. La surcharge gazole facturée (TAXD, `FRNT = 'GAZ'`) est calculée à partir de cet indice : l'API et la base se recoupent donc entre elles.

## Anomalies injectées (2 % des lignes), toutes tracées

`_verite_terrain/anomalies_lignes.csv` donne pour chaque anomalie : le fichier, le n° de ligne (hors en-tête), la clé, la colonne, le type, la valeur d'origine et la valeur injectée.

| Type | Exemple |
|---|---|
| MISSING_VALUE | Colonne NOT NULL ou clé métier vide (y compris parfois la clé primaire) |
| DUPLICATE_EXACT | Même ligne deux fois dans le fichier |
| DUPLICATE_KEY | Même clé primaire, valeurs différentes |
| ORPHAN_FK | `CLT = ZC10234`, `ORTR = 94001234` (uniquement vers des tables générées) |
| DATE_FORMAT | `15/03/2024`, `20240315`, `15-MAR-24`, `15.03.2024` |
| NUMBER_FORMAT | `1 234,56`, `823.43 EUR`, `823,43€` |
| OUT_OF_RANGE | Montant ×1000, 99 999 km, heure 27,5, date 1900-01-01 / 2099-12-31 |
| INCONSISTENT | Livraison avant chargement, TTC < HT, clôture avant création |
| WHITESPACE_CASE | `" c10234 "`, `Ter` |
| TOO_LONG | Valeur plus longue que la colonne Oracle |
| ENCODING | Mojibake `Ã©` |
| UNIT_VARIANT | `TONNES`, `m3`, `PAL` au lieu de `TO`, `M3`, `PA` |

**Fichiers cassés** (`anomalies_fichiers.csv`, 12 fichiers) : colonne en trop ou manquante, dernière ligne tronquée, encodage Windows-1252, fichier vide, séparateur `,`, en-tête absent.

**Effets en cascade voulus** : quand la clé d'un conducteur, d'une commande ou d'une séquence est effacée, ou quand un fichier est vide, des faits pointent vers un membre absent. C'est l'occasion de montrer la gestion des **membres inconnus** (ligne « -1 / Inconnu ») plutôt que la suppression.

## Règles métier du projet réel, reproduites

Agence `07` et fournisseur `TLS` à exclure, lignes TAXD `FRNT = 'TEXTE'` à filtrer, avoirs (`TYPC_NCD = 'A'`), gratuits (`TAXA = 'GR'`), hors facturation (`H`), commandes non réalisées, éléments inactifs (`UTILE = 'N'`), personnel non conducteur (`TYPC_AGE <> 'CO'`).

## Données personnelles (RGPD, C11 / C15 / C20)

`AGEN` contient de fausses données personnelles : date de naissance, n° de permis et de passeport, téléphone, adresse, e-mail en `@exemple-satm.test`. Des conducteurs partent chaque mois (`DTFIN`), ce qui permet de démontrer une purge à N ans.

## Volumes (seed 42)

Environ 4 964 000 lignes (seed 42, 580 commandes par jour ouvré normal). SEQC ~1 460 k, TAXD ~1 203 k, VOYA et OTTP ~731 k, ORTR ~689 k, TAXE ~71 k, VOYA_PB ~57 k, OTSU ~19 k, référentiels ~3 k. Le détail est dans `_verite_terrain/volumes.csv`.

## Code (`omp_gen/`)

| Fichier | Rôle |
|---|---|
| `config.py` | Paramètres, calendrier, saisonnalité |
| `schema.py` | Lecture des métadonnées Oracle |
| `values.py` | Remplissage générique des colonnes techniques, selon le type, la longueur et le nom |
| `dims.py` | Référentiels et évolutions mensuelles |
| `facts.py` | Commandes, voyages, séquences, facturation, problèmes de voyage |
| `anomalies.py` | Injection d'erreurs |
| `writers.py` / `extras.py` | Écriture CSV / JSON / Excel et vérité terrain |
