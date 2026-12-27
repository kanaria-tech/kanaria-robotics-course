"""Five checks that read a program without starting it, and a sixth one that you write.

Each check gets the tree of the program (see interpreter.read) and yields its complaints: the place in the tree, and a sentence.
ast.walk(tree) goes to every part of the tree. The lecture explains the tree in topic D6.3.
"""
import ast

SKILLS = ("see", "to_table", "seat", "free", "pick", "put", "say", "range")
TABLE_LENGTH = 1.2                                      # metres
FRAME_OF = {"see": "camera", "to_table": "table", "seat": "table"}          # in which frame is the answer of this skill?


def called(part):
    """The name of the skill if this part of the tree is a call, else nothing."""
    return part.func.id if isinstance(part, ast.Call) and isinstance(part.func, ast.Name) else ""


def words(tree):
    """Does the program use only the skills of this robot?"""
    for part in ast.walk(tree):
        if isinstance(part, (ast.Import, ast.ImportFrom)):
            yield part, "import is not allowed"
        elif isinstance(part, ast.Attribute):
            yield part, f"the dot is not allowed (.{part.attr})"
        elif isinstance(part, ast.Call) and called(part) not in SKILLS and not isinstance(part.func, ast.Attribute):
            yield part, f"this robot has no skill {called(part) or 'like this'}"


def numbers(tree):
    """Is a number in a calculation or in a place longer than the table? Then somebody has probably mixed up the units."""
    for part in ast.walk(tree):
        if isinstance(part, (ast.BinOp, ast.Tuple)):
            for n in ast.iter_child_nodes(part):
                n = n.operand if isinstance(n, ast.UnaryOp) else n
                if isinstance(n, ast.Constant) and type(n.value) in (int, float) and abs(n.value) > TABLE_LENGTH:
                    yield n, f"{n.value} metres is longer than the table"


def frame(part, known):
    """The label of a value: camera, table, or nothing if this check does not know it."""
    if called(part):
        return FRAME_OF.get(called(part), "")
    if isinstance(part, ast.Name):
        return known.get(part.id, "")
    return next(filter(None, (frame(p, known) for p in ast.iter_child_nodes(part))), "")


def frames(tree):
    """Does the arm get a place that is still in the frame of the camera?"""
    known = {}                                          # name of a value -> its label
    parts = [p for p in ast.walk(tree) if isinstance(p, (ast.Assign, ast.Call))]
    for part in sorted(parts, key=lambda p: (p.lineno, p.col_offset)):      # in the order of the lines
        if isinstance(part, ast.Assign):
            for name in ast.walk(part.targets[0]):      # x, y, z = to_table(seen): all three get the label
                if isinstance(name, ast.Name):
                    known[name.id] = frame(part.value, known)
        elif called(part) in ("pick", "put", "free") and any(frame(a, known) == "camera" for a in part.args):
            yield part, f"{called(part)} gets a place in the frame of the camera"


def answers(tree):
    """Does the program throw away the answer of a skill that can fail?"""
    for part in ast.walk(tree):
        if isinstance(part, ast.Expr) and called(part.value) in ("pick", "put", "see", "free"):
            yield part, f"nobody reads the answer of {called(part.value)}"


def loops(tree):
    """Is there a loop that could go on for ever? This check is strict: it accepts no while at all."""
    for part in ast.walk(tree):
        if isinstance(part, ast.While):
            yield part, "a while loop may never end"


def my_check(tree):
    """Your own check (experiment 8). Change it, save the file and reload the world."""
    for part in ast.walk(tree):
        if False:                                       # <- your question to this part of the tree
            yield part, "your sentence"


ALL = {"words": words, "numbers": numbers, "frames": frames, "answers": answers, "loops": loops, "my check": my_check}


def complaints(tree, switched_on):
    """All complaints of the checks that are switched on: [(line, name of the check, sentence), ...]"""
    return sorted({(place.lineno, name, sentence) for name in switched_on for place, sentence in ALL[name](tree)})
