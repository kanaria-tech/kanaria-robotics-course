"""Your part. Set ALARM = "mine", in the panel or in first_year.py, and the program uses this function at the end of every week."""


def my_alarm(missed):
    """Should somebody come and look at the robot? Gives back True or False.

    missed   how many of the 100 cups the hand has missed in each week, for example [2, 1, 12, 3]. The newest week is missed[-1].
             The list begins again after every alarm and after every training. So it can have only one number.
    """
    return missed[-1] > 15                    # one bad week is enough. Can you do better with more than one week?
