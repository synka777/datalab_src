# datalab_src : base source Oracle

Base Oracle AI Database Free dans Docker, utilisée comme source du projet. L'utilisateur applicatif est `OMP`.

## Prérequis

- Docker avec Docker Compose
- Quelques Go d'espace disque pour l'image et la base

## Fichiers

| Fichier | Rôle |
|---|---|
| `docker-compose.yml` | service `oracle-source`, réseau `data_lab`, volume de données |
| `oracle/setup/00_create_omp.sh` | crée l'utilisateur `OMP` dans `FREEPDB1` |
| `oracle/setup/01_create_tables.sh` | crée les tables dans le schéma `OMP` |
| `oracle/sql/01_create_tables_oracle.sql` | définition des 12 tables utilisées |
| `oracle/sql/02_foreign_keys_oracle.sql` | clés étrangères, à passer après le chargement |
| `.env.example` | modèle des variables à renseigner |
| `.env` | mots de passe réels, exclu de Git |

## Installation

### 1. Renseigner les mots de passe

```bash
cp .env.example .env
```

Remplir `ORACLE_PWD` (comptes `SYS` et `SYSTEM`) et `OMP_PWD` (utilisateur `OMP`), sans `$` ni `"`.

### 2. Vérifier la configuration puis démarrer

```bash
docker compose config -q && echo OK
docker compose up -d
docker compose logs -f oracle-source
```

Attendre `DATABASE IS READY TO USE!`, puis `Ctrl+C` (le conteneur continue de tourner).

### 3. Utilisateur OMP

Les scripts de `oracle/setup` s'exécutent à la **création** de la base (volume vide). Les logs doivent alors contenir `User created` et `Grant succeeded`.

Si ce n'est pas le cas, lancer le script à la main :

```bash
docker compose exec oracle-source bash /opt/oracle/scripts/setup/00_create_omp.sh
```

Les tables sont créées dans la foulée par `01_create_tables.sh`. Pour le relancer à la main (sur un schéma vide) :

```bash
docker compose exec oracle-source bash /opt/oracle/scripts/setup/01_create_tables.sh
```

### 4. Vérifier la connexion

```bash
docker compose exec oracle-source sqlplus omp@//localhost:1521/FREEPDB1
```

Saisir `OMP_PWD`, puis `SELECT USER FROM dual;` doit répondre `OMP` et `SELECT COUNT(*) FROM user_tables;` doit répondre `12`.

### 5. Clés étrangères (après le chargement des données)

```bash
docker compose exec oracle-source sqlplus omp@//localhost:1521/FREEPDB1 @/opt/oracle/scripts/sql/02_foreign_keys_oracle.sql
```

`ENABLE NOVALIDATE` conserve les orphelins déjà chargés et contrôle les écritures suivantes.

## Connexion

| Depuis | DSN |
|---|---|
| la machine hôte | `localhost:1521/FREEPDB1` |
| un conteneur du réseau `data_lab` | `oracle-source:1521/FREEPDB1` |

`FREEPDB1` est la base enfichable (PDB) où l'on travaille, contenue dans la base conteneur `FREE` (CDB). Il s'utilise comme nom de service, pas comme SID.

## API source (JSON)

Simule le service web que le script d'extraction interroge. Elle sert les fichiers de `omp_datagen/output/api/`, qui doivent exister avant le démarrage, et `API_SOURCE_KEY` doit être renseignée dans `.env`.

```bash
docker compose up -d --build api-source
curl -H "X-API-Key: <clé>" http://localhost:8001/indice_gazole
```

| Point d'accès | Contenu |
|---|---|
| `GET /indice_gazole` | indice gazole mensuel |
| `GET /voya_pb/{annee}/{mois}?page=1` | problèmes voyage du mois, paginés (`next` donne la page suivante) |

Sans clé ou avec une mauvaise clé : `401`. Mois ou page sans données : `404`. Documentation OpenAPI : http://localhost:8001/docs. Depuis un conteneur du réseau `data_lab` : `http://api-source:8000`.

## Choix techniques

- **Image officielle Oracle**, utilisée sans modification, sans `Dockerfile` (seule l'API source en a un).
- **Tag figé `23.26.3.0`** : environnement reproductible. Avec la 23.26.4.0, les scripts de `setup` peuvent ne pas s'exécuter ([signalement](https://github.com/oracle/docker-images/issues/3161)).
- **Port lié à `127.0.0.1`** : la base n'est pas exposée sur le réseau local.

## Commandes utiles

```bash
docker compose ps          # état du conteneur
docker compose stop        # arrêter, données conservées
docker compose start       # relancer
docker compose down -v     # ATTENTION : supprime le conteneur ET la base
```

Après une modification de `.env`, `docker compose up -d` recrée le conteneur. Cela ne change pas les mots de passe d'une base déjà créée.

## Dépannage

| Message | Cause | Solution |
|---|---|---|
| `Permission denied` sur le script | fichier illisible par `oracle` | `chmod 755 oracle oracle/setup oracle/setup/00_create_omp.sh` |
| `OMP_PWD est vide` | script lancé hors du conteneur, ou conteneur créé sans la variable | passer par `docker compose exec` ; sinon `docker compose up -d --force-recreate` |
| `ORA-01920` | l'utilisateur `OMP` existe déjà | rien à faire |
