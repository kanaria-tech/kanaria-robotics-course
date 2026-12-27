"""Run it with:  python3 test_safety.py     (or with pytest, if it is installed)"""
import math

from safety import must_stop


def test_free_way():
    assert must_stop([3.0, 2.9, 3.1], 0.6) is False


def test_box_ahead():
    assert must_stop([3.0, 0.5, 3.1], 0.6) is True


def test_one_beam_without_echo():
    # many laser drivers report "nan" (not a number) for a beam without an echo
    assert must_stop([math.nan, 0.5, 3.1], 0.6) is True


def test_no_data_at_all():
    assert must_stop([], 0.6) is True


# Write two more tests here. Which other strange lists can a laser send?


if __name__ == "__main__":
    passed = failed = 0
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            try:
                test()
                passed += 1
                print(f"passed  {name}")
            except Exception as error:
                failed += 1
                print(f"FAILED  {name}  ({type(error).__name__}: {error})")
    print(f"{passed} passed, {failed} failed")
    raise SystemExit(1 if failed else 0)          # tells other programs whether all tests have passed
