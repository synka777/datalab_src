#!/bin/bash
# Crée l'utilisateur OMP dans la PDB FREEPDB1.
# Pas de "set -e" ni de "exit" : l'image peut charger ce fichier avec "source".

# FREEPDB1 désigne un conteneur nesté dans la base principale CDB (Container DataBase)
# C'est la base que l'on va utiliser: Oracle FREE, pluggable Database 1

# WHENEVER SQLERROR EXIT SQL.SQLCODE: Arrêt et renvoi de code d'erreur si erreur SQL
# SET DEFINE OFF: est là pour désactiver l'intepretation de variables "&" au cas où le pwd contient des &

if [ -z "$OMP_PWD" ]; then
  echo "ERREUR : OMP_PWD est vide, utilisateur OMP non créé." >&2
else
  sqlplus -s / as sysdba <<SQL
WHENEVER SQLERROR EXIT SQL.SQLCODE
SET DEFINE OFF
ALTER SESSION SET CONTAINER = FREEPDB1;
CREATE USER omp IDENTIFIED BY "${OMP_PWD}" DEFAULT TABLESPACE users QUOTA UNLIMITED ON users;
GRANT CREATE SESSION, CREATE TABLE, CREATE VIEW TO omp;
EXIT
SQL
fi
