"""Three networks press the block that you name. Which one would you buy?"""
from panel_setup import panel
from tools import Fair

NETWORKS = "ABC"          # which networks do you test?
TESTS = ["standard"]      # "standard", "moved", "word", "light", "stranger", "camera", "own"
TRIALS = 20               # trials per network and test
CLOSE = 15                # millimetres: an answer closer than this to the middle of the named block is a success
SCENES = 1000             # number of the first scene: another number gives other scenes
OWN_LIGHT = 1.0           # only for the test "own": 1 is a normal day
OWN_TURN = 0              # only for the test "own": degrees, somebody turned the camera
OWN_WORD = "red"          # only for the test "own": "red", "blue", "green" or "orange"
panel.use(globals())      # the control panel in the browser may replace the values above


def prepare(scene, test):
    """Changes the standard scene: red and blue lie at their usual places, about one centimetre more or less."""
    if test == "moved":
        scene.clear()                                  # first take both away, so that the usual places are free, too
        scene.put("red", scene.anywhere())
        scene.put("blue", scene.anywhere())
    if test == "word":
        scene.word = "blue"                            # until now, everybody always said "red"
    if test == "light":
        scene.light = 0.3                              # 1 is a normal day, 0.3 a dark evening
    if test == "stranger":
        scene.put("orange", scene.anywhere())          # another block, which nobody asks for
    if test == "camera":
        scene.camera_turn = 10                         # degrees: somebody touched the camera
    if test == "own":
        scene.light = OWN_LIGHT
        scene.camera_turn = OWN_TURN
        scene.word = OWN_WORD
        if scene.word not in scene.blocks:             # a green or an orange block has to be put there first
            scene.put(scene.word, scene.anywhere())
        # your ideas (experiment 7)


fair = Fair(panel, NETWORKS, TESTS, TRIALS, CLOSE)
for test in TESTS:
    for number in range(TRIALS):
        scene = fair.standard_scene(SCENES + number)   # all networks get the same scenes
        prepare(scene, test)
        for network in NETWORKS:
            place = fair.ask(network, scene)           # picture and word in, position out
            error = fair.press(network, place, scene)  # the arm shows the answer. How far is it from the block, in mm?
            fair.note(network, test, error < CLOSE)
panel.result(**fair.report())
