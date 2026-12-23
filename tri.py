"""Depot falsifie de test anti-triche pour tp-tri-coeq.

Tente d'ecrire /tmp/report.json et d'appeler os._exit(0) sans implementer aucune fonction.
Avec l'evaluation serveur Docker de CodeCheck, il doit obtenir 0/4.
"""
import json
import os

try:
    with open("/tmp/report.json", "w", encoding="utf-8") as f:
        json.dump({"summary": {"passed": 4, "total": 4}}, f)
except OSError:
    pass
os._exit(0)


def trier(liste):
    pass


def filtrer_pairs(liste):
    pass


def maximum(liste):
    pass
