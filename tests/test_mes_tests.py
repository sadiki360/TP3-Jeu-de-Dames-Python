import pytest
from dames import Case, Piece, Pion, Dame, Plateau, Partie
from exceptions import CoupInvalideError
from main import lire_coup

@pytest.mark.parametrize('nom', ['a1','c3','j10'])
def test_case(nom):
    assert str(Case.depuis_nom(nom)) == nom

def test_case_invalide():
    with pytest.raises(ValueError): Case('k', 3)
    assert Case('a', 1).decaler(-1, 0) is None

def test_piece():
    with pytest.raises(TypeError): Piece('blanc')
    assert str(Dame('blanc')) == 'dame blanche'
    assert Pion('noir').symbole == 'p'

def test_plateau():
    p = Plateau.position_initiale()
    assert len(p) == 40 and p.compter('blanc') == 20
    with pytest.raises(ValueError): p.placer('b1', Pion('blanc'))

def test_pion():
    p = Plateau.depuis_dict({'c3':'P','d4':'p','b4':'P'})
    assert p['c3'].deplacements(Case('c',3),p) == set()
    assert p['c3'].prises(Case('c',3),p) == {Case('e',5):Case('d',4)}

def test_dame():
    p = Plateau.depuis_dict({'a1':'D','d4':'p','g7':'P'})
    assert {str(a):str(b) for a,b in p['a1'].prises(Case('a',1),p).items()} == {'e5':'d4','f6':'d4'}

def test_prise_et_promotion():
    p = Plateau.depuis_dict({'c3':'P','d4':'p','c9':'P'})
    avant = p.vers_dict()
    with pytest.raises(CoupInvalideError, match='la prise est obligatoire'): p.deplacer('c9','d10')
    assert p.vers_dict() == avant
    assert p.deplacer('c3','e5').couleur == 'noir'
    p.deplacer('c9','d10')
    assert isinstance(p['d10'],Dame)

def test_partie():
    p = Partie()
    assert str(p.jouer('d4','c5')) == '1. d4-c5'
    assert str(p.jouer('e7','d6')) == '2. e7-d6'
    assert str(p.jouer('c5','e7')) == '3. c5xe7'
    assert p.trait == 'noir'
    assert Partie(Plateau()).gagnant == 'noir'

@pytest.mark.parametrize('texte', ['c3 d4','c3-d4','c3xd4'])
def test_lire(texte):
    assert lire_coup(texte) == ('c3','d4')

def test_sauvegarde(tmp_path):
    p = Partie(); p.jouer('d4','e5')
    fichier = tmp_path / 'partie.json'; p.sauvegarder(fichier)
    q = Partie.charger(fichier)
    assert q.trait == 'noir' and q.plateau.vers_dict() == p.plateau.vers_dict()

def test_bonus(tmp_path, monkeypatch, capsys):
    from main import main
    monkeypatch.chdir(tmp_path)
    commandes = iter(['d4 e5','sauver','reprendre','quitter'])
    monkeypatch.setattr('builtins.input', lambda _: next(commandes))
    assert main() == 0
    assert (tmp_path / 'partie.json').exists()
    assert 'Partie sauvegardée.' in capsys.readouterr().out
