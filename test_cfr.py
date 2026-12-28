from cfr import strategie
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

# "python3 -m pytest" écrit dans le terminal permet de faire le contrôle des tests