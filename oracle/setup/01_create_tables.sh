#!/bin/bash
# Crée les 12 tables dans le schéma OMP (après 00_create_omp.sh).
# Pas de "set -e" ni de "exit" : l'image peut charger ce fichier avec "source".

# Connexion en SYSDBA (aucun mot de passe à passer), puis CURRENT_SCHEMA = OMP
# pour que les tables appartiennent à OMP et non à SYS.
# NLS_LANG : le fichier .sql est en UTF-8 (commentaires accentués).
NLS_LANG=.AL32UTF8 sqlplus -s / as sysdba <<SQL
WHENEVER SQLERROR EXIT FAILURE
ALTER SESSION SET CONTAINER = FREEPDB1;
ALTER SESSION SET CURRENT_SCHEMA = OMP;
@/opt/oracle/scripts/sql/01_create_tables_oracle.sql
SQL
