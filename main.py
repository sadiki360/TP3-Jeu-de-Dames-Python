"""Jouer aux dames à deux dans le terminal : chaque joueur tape son coup, comme c3 d4."""
from dames import Partie
from exceptions import ErreurDames


def lire_coup(texte: str) -> tuple[str, str]:
    """« c3 d4 », « c3-d4 » ou « d4xf6 » donnent ("c3", "d4"). Sinon ValueError."""
    morceaux = texte.replace("-", " ").replace("x", " ").split()
    if len(morceaux) != 2:
        raise ValueError("tapez deux cases, par exemple c3 d4")
    return tuple(morceaux)


def main() -> int:
    partie = Partie()
    print(partie.plateau)
    while partie.gagnant is None:
        texte = input(f"{partie.trait} > ").strip()
        if texte == "quitter":
            print("Partie abandonnée.")
            return 0
        try:
            if texte == "sauver":
                partie.sauvegarder("partie.json")
                print("Partie sauvegardée.")
                continue
            if texte == "reprendre":
                partie = Partie.charger("partie.json")
                print(partie.plateau)
                continue
            coup = partie.jouer(*lire_coup(texte))
        except (ErreurDames, ValueError, OSError) as erreur:
            print(f"Refusé : {erreur}")
            continue
        print(coup)
        print(partie.plateau)
    print(f"Les {partie.gagnant}s gagnent !")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
