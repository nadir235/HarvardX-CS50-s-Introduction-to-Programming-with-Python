from um import count

def test_single_um():
    assert count("um") == 1
    assert count("Um?") == 1
    assert count("hello, um, world") == 1

def test_multiple_um():
    assert count("Um, thanks, um...") == 2
    assert count("um um um") == 3
    assert count("UM! Um. uM?") == 3

def test_no_um():
    assert count("yummy") == 0
    assert count("umbrella") == 0
    assert count("album") == 0
    assert count("Umami is tasty") == 0
