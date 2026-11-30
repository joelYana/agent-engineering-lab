from hello import hello

def test_default():
    hello() == "hello, world"

def test_argument():
    for name in ["Lamine", "Raphinha", "Gordon"]:
        assert hello(name) == f"hello, {name}"