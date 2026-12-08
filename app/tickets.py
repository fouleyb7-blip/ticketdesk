"""Gestion des priorités de tickets."""

PRIORITES = {"basse": 1, "normale": 2, "haute": 3, "critique": 4}


def niveau_priorite(nom):
    """Retourne le niveau numérique d'une priorité (casse et espaces ignorés)."""
    cle = nom.strip().lower()
    if cle not in PRIORITES:
        raise ValueError(f"Priorité inconnue : {nom}")
    return PRIORITES[cle]
