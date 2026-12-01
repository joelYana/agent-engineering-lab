from bank import value

def test_retorna_0():
    assert value("heLLo") == 0
    assert value("  hello") == 0

def test_retorna_20():
    assert value("Hey") == 20
    assert value("Hi") == 20

def test_retorna_100():
    assert value("There you are") == 100
    assert value("Oh hello") == 100