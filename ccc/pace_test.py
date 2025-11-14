from .contest import generate_pace_sequence


def test_generate_pace_sequence_2():
    """Test generate_pace_sequence(2) returns [0, 5, 5, 0]"""
    result = generate_pace_sequence(0, 2)
    assert result == [0, 5, 5, 0]


def test_generate_pace_sequence_5():
    """Test generate_pace_sequence(5) returns [0, 5, 4, 3, 4, 5, 0]"""
    result = generate_pace_sequence(0, 5)
    assert result == [0, 5, 4, 3, 4, 5, 0]


def test_generate_pace_sequence_negative_7():
    """Test generate_pace_sequence(-7) returns [0, -5, -4, -3, -2, -3, -4, -5, 0]"""
    result = generate_pace_sequence(0, -7)
    assert result == [0, -5, -4, -3, -2, -3, -4, -5, 0]
