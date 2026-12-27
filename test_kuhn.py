from kuhn import gain
def test_pbp():
    assert gain([3,1],"pbp") == -1
def test_bp():
    assert gain([1,3],"bp") == 1
def test_pp():
    assert gain([3,1],"pp") == 1
    assert gain([1,3],"pp") == -1
def test_bb():
    assert gain([3,2],"bb") == 2
    assert gain([2,3],"bb") == -2
def test_pbb():
    assert gain([2,1],"pbb") == 2
    assert gain([1,2],"pbb") == -2

# "python3 -m pytest" écrit dans le terminal permet de faire le contrôle des 5 tests 