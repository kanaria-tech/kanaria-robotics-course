"""The brain of the safety node, tested without ROS and without a robot"""
import math
from safety import must_stop

def test_free_way():
    assert must_stop([3.0, 2.9, 3.1], 0.6) is False

def test_box_ahead():
    assert must_stop([3.0, 0.5, 3.1], 0.6) is True

def test_one_beam_without_echo():
    # a laser reports "nan" for a beam without an echo
    assert must_stop([math.nan, 0.5, 3.1], 0.6) is True

def test_no_data_at_all():
    assert must_stop([], 0.6) is True
