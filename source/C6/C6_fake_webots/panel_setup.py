"""stand-in for the control panel: the programs of the exercises run without Webots and without a browser"""


class panel:
    use = show = result = draw = staticmethod(lambda *a, **k: None)
