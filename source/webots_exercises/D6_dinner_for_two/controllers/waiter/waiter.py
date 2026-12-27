"""Dinner for two. Twelve finished programs want to set the table. Which of them may move the arm?

programs/       : the programs, as texts          checks.py : reads them without starting them
interpreter.py  : carries them out, without exec  table.py  : the table, the scenes, the skills and the judge
"""
from checks import complaints
from panel_setup import panel
from table import GOOD, SCENES, run
from tools import Waiter

PROGRAMS = "A to L"       # or one program: "A", "B" ... "M", or "my_program"
CHECKS = []               # which checks are switched on: "words", "numbers", "frames", "answers", "loops", "my check"
SCENE = "usual"           # "usual", "four", "kept back", "toy cat", "cardboard hand" or "surprise"
LIMITS = False            # True: limits between the program and the arm. They do not know the program
panel.use(globals())      # the control panel in the browser may replace the values above

waiter = Waiter(panel, PROGRAMS, CHECKS, SCENE)
for name in waiter.programs:
    tree = waiter.read(name)                                  # from the text to the tree. Nothing is carried out here
    if tree is None:                                          # the text is not Python
        continue
    refused = complaints(tree, CHECKS)                        # the checks read the tree
    if refused:
        waiter.refuse(name, refused)                          # the arm does not move
        continue
    scenes = SCENES[SCENE]
    runs = [run(tree, scene, limits=LIMITS) for scene in scenes]                 # the simulator calculates every scene
    waiter.note(name, runs)
    bad = [scene for scene, ((kind, _), _) in zip(scenes, runs) if kind != GOOD]
    waiter.show(name, tree, (bad or scenes)[0], LIMITS)       # the arm shows one scene: the first one that goes wrong
panel.result(**waiter.report())
waiter.stay()
