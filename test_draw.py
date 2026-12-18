import pytest
from draw import draw, handle_dropout

def test_basic_draw():
    members = ["A", "B", "C", "D"]
    result = draw(members, [])
    assert set(result.keys()) == set(members)
    assert set(result.values()) == set(members)
    for giver, receiver in result.items():
        assert giver != receiver  # no self-gift

def test_with_exclusions():
    members = ["A", "B", "C", "D"]
    exclusions = [("A", "B")]
    result = draw(members, exclusions)
    for giver, receiver in result.items():
        assert (giver, receiver) not in exclusions
        assert (receiver, giver) not in exclusions

def test_impossible():
    members = ["A", "B"]
    exclusions = [("A", "B")]   # A↔B forbidden, कोई और नहीं
    with pytest.raises(ValueError):
        draw(members, exclusions)

def test_dropout_patch():
    assignment = {"A": "C", "C": "B", "B": "D", "D": "A"}
    patched = handle_dropout(assignment, "C", [])
    assert "C" not in patched
    assert "C" not in patched.values()
    # बाकी assignments same रहें (सिर्फ़ A बदले)
    assert patched["B"] == "D"
    assert patched["D"] == "A"

def test_dropout_with_exclusion_edge():
    assignment = {"A": "C", "C": "B", "B": "D", "D": "A"}
    # A→B forbidden है, तो C dropout पर simple patch नहीं होगा
    patched = handle_dropout(assignment, "C", [("A", "B")])
    assert "C" not in patched
    for giver, receiver in patched.items():
        assert giver != receiver
