#!/usr/bin/env python3
"""Vérifie qu'un document produit respecte les règles d'écriture de CLAUDE.md.

Usage : python3 scripts/verif_regles.py fichier1.md [fichier2.md ...]
Code de sortie 1 si une règle est enfreinte.
"""
import re
import sys
from pathlib import Path

INTERDITS = [
    (r"—", "tiret cadratin"),
    (r"–", "tiret demi-cadratin (à remplacer par une virgule ou « à »)"),
    (r"[←-⇿⟰-⟿⤀-⥿]", "flèche"),
    (r"[\U0001F000-\U0001FAFF☀-➿]", "emoji ou icône"),
    (r"(?<![\w])\*(?![\w])|\*\*", "astérisque décoratif"),
    (r"(?i)\bfort(e)? de\b", "formule creuse « fort de »"),
    (r"(?i)passionn[ée]", "formule creuse « passionné »"),
    (r"(?i)\bdynamique\b", "formule creuse « dynamique »"),
    (r"(?i)je me permets", "formule creuse « je me permets »"),
    (r"(?i)galitt|sopra", "nom interdit (mission CA-CIB)"),
    (r"(?i)\bVAE\b|\bCNAM\b|validation des acquis", "VAE ou CNAM"),
    (r"(?i)six sigma", "Lean Six Sigma"),
    (r"(?i)certifi\w* prosci|prosci certifi", "certification Prosci"),
    (r"(?i)bilingue|anglais courant|fluent", "anglais bilingue ou courant"),
    (r"(?i)\b\d+\s*ans d.exp[ée]rience", "total d'années d'expérience"),
    (r"(?i)\b\d+\s*ans (en|de) (cabinet|conseil)", "années en cabinet de conseil"),
]


def check(path):
    txt = Path(path).read_text(encoding="utf-8")
    erreurs = []
    for i, ligne in enumerate(txt.splitlines(), 1):
        # la syntaxe markdown de structure (#, >, @, -) n'est pas du contenu
        contenu = re.sub(r"^(#{1,4} |>>? |@ |- )", "", ligne)
        for motif, nom in INTERDITS:
            if re.search(motif, contenu):
                erreurs.append(f"{path}:{i}: {nom} : {ligne.strip()[:90]}")
    return erreurs


def main():
    toutes = []
    for f in sys.argv[1:]:
        toutes += check(f)
    if toutes:
        print("\n".join(toutes))
        sys.exit(1)
    print(f"OK, aucune règle enfreinte ({len(sys.argv) - 1} fichier(s)).")


if __name__ == "__main__":
    main()
