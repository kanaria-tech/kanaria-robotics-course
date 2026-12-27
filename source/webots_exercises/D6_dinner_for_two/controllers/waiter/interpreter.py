"""Carries out the program of a model, step by step, without exec. You do not need to change this file.

exec(text) would give a program everything that Python can do on this computer: files, network, other programs.
Here it is the other way round. Python only turns the text into a tree (the module ast), and this file walks through the tree.
What is not written in this file does not exist for the program: no import, no files, no dot, no functions besides the skills.
"""
import ast
import operator

LONGEST_TEXT, DEEPEST_TREE = 4000, 40                  # letters in a program, and levels of its tree
LARGEST, DEEPEST, MOST = 1e6, 3, 100                   # numbers, lists in lists, and values in one list (with all lists in it)
CALCULATE = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
COMPARE = {ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Lt: operator.lt, ast.LtE: operator.le, ast.Gt: operator.gt,
           ast.GtE: operator.ge, ast.Is: operator.is_, ast.IsNot: operator.is_not,
           ast.In: lambda a, b: a in b, ast.NotIn: lambda a, b: a not in b}


class BrokeOff(Exception):
    """The program cannot go on. The text says why, in words that a person (or a model) can use for a repair."""


class NeverEnds(Exception):
    """The program has used up its steps."""


class _Break(Exception):
    pass


class _Continue(Exception):
    pass


def read(text):
    """From the text to the tree. Nothing is carried out here."""
    if len(text) > LONGEST_TEXT:
        raise BrokeOff(f"the program is longer than {LONGEST_TEXT} letters")
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        raise BrokeOff(f"line {e.lineno or 1}: this is not Python ({e.msg})") from None
    except (ValueError, MemoryError, RecursionError):
        raise BrokeOff("Python cannot read this text") from None
    level, levels = [tree], 0
    while level:                                                            # the children, their children, and so on
        level, levels = [child for part in level for child in ast.iter_child_nodes(part)], levels + 1
        if levels > DEEPEST_TREE:
            raise BrokeOff("too many brackets in brackets")
    return tree


class Interpreter:
    """skills: name -> (function, how many values it needs). steps: after so many small steps the program is stopped.
    watch(line): is called before every line, so that the board can show it."""

    def __init__(self, skills, steps=1000, watch=None):
        self.skills, self.steps, self.watch = skills, steps, watch or (lambda line: None)
        self.names, self.line = {}, 0

    def run(self, tree):
        try:
            self.block(tree.body)
        except (_Break, _Continue):
            raise BrokeOff(f"line {self.line}: break and continue belong into a loop") from None

    def count(self):
        self.steps -= 1
        if self.steps < 0:
            raise NeverEnds("no end after so many steps")

    def stop(self, why):
        raise BrokeOff(f"line {self.line}: {why}")

    # ---------- the commands
    def block(self, commands):
        for command in commands:
            self.line = command.lineno
            self.watch(self.line)
            self.count()
            how = getattr(self, "do_" + type(command).__name__, None)       # the command If is carried out by do_If
            if how is None:
                self.stop(f"the command {type(command).__name__} does not exist here")
            how(command)

    def do_Expr(self, c):
        self.value(c.value)

    def do_Pass(self, c):
        pass

    def do_Break(self, c):
        raise _Break

    def do_Continue(self, c):
        raise _Continue

    def do_Assign(self, c):
        result = self.value(c.value)
        for target in c.targets:
            self.store(target, result)

    def do_AugAssign(self, c):                                              # problems += 1
        self.store(c.target, self.calculate(c.op, self.value(c.target), self.value(c.value)))

    def do_If(self, c):
        self.block(c.body if self.value(c.test) else c.orelse)

    def do_While(self, c):
        while True:
            self.line = c.lineno                                            # the question of the loop is asked in its first line
            if not self.value(c.test):
                break
            self.count()
            if not self.once(c):
                return
        self.block(c.orelse)

    def do_For(self, c):
        many = self.value(c.iter)
        if not isinstance(many, (list, tuple, range)):
            self.stop("for needs a list or range(...)")
        for one in many:
            self.line = c.lineno
            self.count()
            self.store(c.target, one)
            if not self.once(c):
                return
        self.block(c.orelse)

    def once(self, loop):
        """One round of a loop. False: the program has said break."""
        try:
            self.block(loop.body)
        except _Break:
            return False
        except _Continue:
            pass
        return True

    def store(self, target, result):
        if isinstance(target, ast.Name):
            if target.id in self.skills:
                self.stop(f"{target.id} is a skill and cannot get a new meaning")
            self.names[target.id] = result
        elif isinstance(target, (ast.Tuple, ast.List)):                     # x, y, z = to_table(seen)
            if not isinstance(result, (tuple, list)) or len(result) != len(target.elts):
                self.stop(f"{len(target.elts)} names need {len(target.elts)} values, but there is {say(result)}")
            for part, one in zip(target.elts, result):
                self.store(part, one)
        else:
            self.stop("a value can only be stored under a name")

    # ---------- the values
    def value(self, v):
        how = getattr(self, "get_" + type(v).__name__, None)
        if how is None:
            self.stop("the dot does not exist here" if isinstance(v, ast.Attribute) else f"{type(v).__name__} does not exist here")
        return how(v)

    def get_Constant(self, v):
        if not (v.value is None or isinstance(v.value, (bool, int, float, str))):
            self.stop("this kind of value does not exist here")
        return self.small(v.value)

    def get_Name(self, v):
        if v.id in self.names:
            return self.names[v.id]
        self.stop(f"nobody has told the robot what {v.id} is")

    def get_Tuple(self, v):
        return self.small(tuple(self.value(e) for e in v.elts))

    def get_List(self, v):
        return self.small([self.value(e) for e in v.elts])

    def get_JoinedStr(self, v):                                             # f"{thing} is on the table."
        parts = []
        for part in v.values:
            if isinstance(part, ast.FormattedValue):
                if part.format_spec is not None or part.conversion != -1:
                    self.stop("only plain {name} is possible in a text")
                parts.append(say(self.value(part.value)))
            else:
                parts.append(str(part.value))
        return self.small("".join(parts))

    def get_BoolOp(self, v):                                                # and, or: like Python, it stops as soon as it knows
        for part in v.values:
            result = self.value(part)
            if bool(result) == isinstance(v.op, ast.Or):
                return result
        return result

    def get_UnaryOp(self, v):
        result = self.value(v.operand)
        if isinstance(v.op, ast.Not):
            return not result
        if isinstance(v.op, ast.USub) and number(result):
            return -result
        self.stop(f"this cannot be calculated with {say(result)}")

    def get_BinOp(self, v):
        return self.calculate(v.op, self.value(v.left), self.value(v.right))

    def calculate(self, op, a, b):
        if type(op) not in CALCULATE or not (number(a) and number(b)):
            self.stop(f"this cannot be calculated: {say(a)} and {say(b)}")
        if isinstance(op, ast.Div) and b == 0:
            self.stop("division by zero")
        return self.small(CALCULATE[type(op)](a, b))

    def get_Compare(self, v):
        left = self.value(v.left)
        for op, right in zip(v.ops, v.comparators):
            right = self.value(right)
            try:
                if not COMPARE[type(op)](left, right):
                    return False
            except TypeError:
                self.stop(f"{say(left)} and {say(right)} cannot be compared")
            left = right
        return True

    def get_Subscript(self, v):                                             # place[0]
        many, which = self.value(v.value), v.slice
        which = self.value(getattr(which, "value", which) if type(which).__name__ == "Index" else which)      # Index: Python 3.8
        if not isinstance(many, (tuple, list)) or not isinstance(which, int) or not -len(many) <= which < len(many):
            self.stop(f"{say(many)} has no part number {say(which)}")
        return many[which]

    def get_Call(self, v):
        if not isinstance(v.func, ast.Name):
            self.stop("the dot does not exist here")
        if v.func.id not in self.skills:
            self.stop(f"this robot has no skill {v.func.id}")
        skill, needs = self.skills[v.func.id]
        if v.keywords or len(v.args) != needs or any(isinstance(a, ast.Starred) for a in v.args):
            self.stop(f"{v.func.id} needs {needs} value{'s' * (needs != 1)}")
        values = [self.value(a) for a in v.args]
        self.count()
        try:
            return skill(*values)
        except (TypeError, ValueError) as e:
            self.stop(str(e))

    def small(self, result):
        """Nothing may grow without limits: a number or a text that doubles in each step would fill the memory."""
        if number(result) and not abs(result) <= LARGEST:
            self.stop("this number is too large")
        if isinstance(result, str) and len(result) > 200:
            self.stop("this text is too long")
        if isinstance(result, (tuple, list)) and (depth(result) > DEEPEST or values(result) > MOST):
            self.stop("this list is too large")
        return result


def number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def depth(x):
    return 1 + max(map(depth, x), default=0) if isinstance(x, (tuple, list)) else 0


def values(x):
    """How many values are in this list? A list in the list counts too, also an empty one."""
    return sum(1 + values(one) for one in x) if isinstance(x, (tuple, list)) else 0


def say(x):
    """A value in words. A place is given in metres with two digits."""
    if isinstance(x, (tuple, list)):
        return "(" + ", ".join(map(say, x)) + ")"
    return "nothing (None)" if x is None else f"{x:.2f}" if isinstance(x, float) else str(x)
