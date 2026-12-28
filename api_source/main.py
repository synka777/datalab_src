"""API source : sert les JSON produits par le générateur, comme le ferait un service externe."""
import json
import os
import secrets
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.security import APIKeyHeader

DONNEES = Path(os.environ.get("DONNEES", "/data"))
CLE_ATTENDUE = os.environ["API_SOURCE_KEY"]

entete_cle = APIKeyHeader(name="X-API-Key", auto_error=False)


def verifier_cle(cle: str | None = Depends(entete_cle)):
    """Refuse la requête si l'en-tête X-API-Key est absent ou faux."""
    if cle is None or not secrets.compare_digest(cle.encode(), CLE_ATTENDUE.encode()):
        raise HTTPException(status_code=401, detail="Clé d'API absente ou invalide")


app = FastAPI(title="API source OMP (données fictives)", dependencies=[Depends(verifier_cle)])


def lire_json(chemin: Path):
    if not chemin.is_file():
        raise HTTPException(status_code=404, detail="Aucune donnée pour cette demande")
    return json.loads(chemin.read_text(encoding="utf-8"))


@app.get("/indice_gazole")
def indice_gazole():
    return lire_json(DONNEES / "indice_gazole" / "indice_gazole.json")


@app.get("/voya_pb/{annee}/{mois}")
def voya_pb(annee: int, mois: int, page: int = Query(1, ge=1)):
    """Problèmes voyage d'un mois donné, page par page."""
    contenu = lire_json(DONNEES / "voya_pb" / str(annee) / f"{mois:02d}" / f"page_{page:03d}.json")
    # Dans le fichier, "next" est un nom de fichier : on le remplace par l'adresse à appeler
    if contenu["next"]:
        contenu["next"] = f"/voya_pb/{annee}/{mois}?page={page + 1}"
    return contenu
