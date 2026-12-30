from cfr import strategie
from cfr import valeur
from cfr import cfr
def test_strategie ():
    assert strategie([-5,-5]) == (0.5,0.5)
    assert strategie([0,0]) == (0.5,0.5)
    assert strategie([-5,5])==(0,1)
    assert strategie([5,-5])==(1,0)
    assert strategie([5,4])==(5/9,4/9)
def test_strategie_memoire():
    regrets=[2,-5]
    strategie(regrets)
    assert regrets == [2,-5] # vérifier que la fonction strategie ne modifie pas la liste de regrets initiale
def test_valeur():
    assert valeur([2, 1],"pb",{}) == 0.5
    assert valeur([3, 1],"",{}) == 1.125
    assert valeur([1, 3],"",{}) == -0.875
def test_cfr():
    assert cfr([2, 1], "pb", {}, 1, 1, {}) == 0.5
    assert cfr([3, 1], "", {}, 1, 1, {}) == 1.125
    assert cfr([1, 3], "", {}, 1, 1, {}) == -0.875
def test_cfr_memoire():
    m = {}
    c = {}
    cfr([2, 1], "", m, 1, 1, c)
    assert m == {"2": [-0.375, 0.375], "1p": [-0.125, 0.125], "2pb": [-0.75, 0.75], "1b": [0.25, -0.25]}
    assert c == {"2": [0.5, 0.5], "1p": [0.5, 0.5], "2pb": [0.25, 0.25], "1b": [0.5, 0.5]}

# "python3 -m pytest" écrit dans le terminal permet de faire le contrôle des tests