from .contest import generate_sequence_from_idle, generate_sequence


def test_generate_sequence_from_idle_0():
    result = generate_sequence_from_idle(0)
    assert result == [0, 0]


def test_generate_sequence_from_idle_1():
    result = generate_sequence_from_idle(1)
    assert result == [0, 5, 0]


def test_generate_sequence_from_idle_2():
    result = generate_sequence_from_idle(2)
    assert result == [0, 5, 5, 0]


def test_generate_sequence_from_idle_3():
    result = generate_sequence_from_idle(3)
    assert result == [0, 5, 4, 5, 0]


def test_generate_sequence_from_idle_4():
    result = generate_sequence_from_idle(4)
    assert result == [0, 5, 4, 4, 5, 0]


def test_generate_sequence_from_idle_5():
    result = generate_sequence_from_idle(5)
    assert result == [0, 5, 4, 3, 4, 5, 0]


def test_generate_sequence_from_idle_6():
    result = generate_sequence_from_idle(6)
    assert result == [0, 5, 4, 3, 3, 4, 5, 0]


def test_generate_sequence_from_idle_7():
    result = generate_sequence_from_idle(7)
    assert result == [0, 5, 4, 3, 2, 3, 4, 5, 0]


def test_generate_sequence_from_idle_8():
    result = generate_sequence_from_idle(8)
    assert result == [0, 5, 4, 3, 2, 2, 3, 4, 5, 0]


def test_generate_sequence_from_idle_9():
    result = generate_sequence_from_idle(9)
    assert result == [0, 5, 4, 3, 2, 1, 2, 3, 4, 5, 0]


def test_generate_sequence_from_idle_10():
    result = generate_sequence_from_idle(10)
    assert result == [0, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 0]


def test_generate_sequence_from_idle_11():
    result = generate_sequence_from_idle(11)
    assert result == [0, 5, 4, 3, 2, 1, 1, 1, 2, 3, 4, 5, 0]


def test_generate_sequence_from_idle_12():
    result = generate_sequence_from_idle(12)
    assert result == [0, 5, 4, 3, 2, 1, 1, 1, 1, 2, 3, 4, 5, 0]


def test_generate_sequence_from_idle_13():
    result = generate_sequence_from_idle(13)
    assert result == [0, 5, 4, 3, 2, 1, 1, 1, 1, 1, 2, 3, 4, 5, 0]


def test_generate_sequence_from_idle_14():
    result = generate_sequence_from_idle(14)
    assert result == [0, 5, 4, 3, 2, 1, 1, 1, 1, 1, 1, 2, 3, 4, 5, 0]


def test_generate_sequence_from_idle_15():
    result = generate_sequence_from_idle(15)
    assert result == [0, 5, 4, 3, 2, 1, 1, 1, 1, 1, 1, 1, 2, 3, 4, 5, 0]


def test_generate_sequence_from_idle_negative_7():
    result = generate_sequence_from_idle(-7)
    assert result == [0, -5, -4, -3, -2, -3, -4, -5, 0]


def test_generate_sequence_from_idle_negative_9():
    result = generate_sequence_from_idle(-9)
    assert result == [0, -5, -4, -3, -2, -1, -2, -3, -4, -5, 0]


def test_generate_sequence_3_start_4():
    result = generate_sequence(3, startpace=4)
    assert result == [4, 4, 5]


def test_generate_sequence_5_start_2():
    result = generate_sequence(5, startpace=2)
    assert result == [2, 2, 3, 4, 5]


def test_generate_sequence_7_start_3():
    result = generate_sequence(7, startpace=3)
    assert result == [3, 2, 1, 2, 3, 4, 5]


def test_generate_sequence_10_start_4():
    result = generate_sequence(10, startpace=4)
    assert result == [4, 3, 2, 1, 1, 1, 2, 3, 4, 5]


def test_generate_sequence_8_start_1():
    result = generate_sequence(8, startpace=1)
    assert result == [1, 1, 1, 1, 2, 3, 4, 5]


def test_generate_sequence_6_start_5():
    result = generate_sequence(6, startpace=5)
    assert result == [5, 4, 3, 3, 4, 5]


def test_generate_sequence_4_start_3():
    result = generate_sequence(4, startpace=3)
    assert result == [3, 3, 4, 5]


def test_generate_sequence_12_start_2():
    result = generate_sequence(12, startpace=2)
    assert result == [2, 1, 1, 1, 1, 1, 1, 1, 2, 3, 4, 5]


def test_generate_sequence_15_start_3():
    result = generate_sequence(15, startpace=3)
    assert result == [3, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 3, 4, 5]


def test_generate_sequence_negative_5_start_4():
    result = generate_sequence(-5, startpace=4)
    assert result == [-4, -3, -3, -4, -5]


def test_generate_sequence_negative_10_start_2():
    result = generate_sequence(-10, startpace=2)
    assert result == [-2, -1, -1, -1, -1, -1, -2, -3, -4, -5]
