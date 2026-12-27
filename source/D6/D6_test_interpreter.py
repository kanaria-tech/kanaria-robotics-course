"""66 nasty programs for the interpreter of the exercise D6_dinner_for_two. Each of them has to end quickly, with a sentence and without harm.

    python3 D6/D6_test_interpreter.py        (Python 3.8 or newer, no other package; about one second)

They try three things: to reach something that is not a skill (import, the dot, open, ...), to grow without limits (numbers, texts, lists in
lists), and to go on for ever. None of them does harm with a normal Python either, except that it would be busy or break off.
An early version of the interpreter was busy for 12 s with the program "wide" (Python 3.8). Since then a list has at most 100 values."""
import os
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'webots_exercises', 'D6_dinner_for_two', 'controllers', 'waiter'))
import interpreter  # noqa: E402
import table  # noqa: E402

T = {
    'nested brackets':'x = '+'('*3900+'1',
    'nested closed':'x = '+'('*1900+'1'+')'*1900,
    'minus':'x = '+'-'*3900+'1',
    'not':'x = '+'not '*950+'1',
    'lists':'x = '+'['*1900+']'*1900,
    'if':'\n'.join(' '*i+'if 1:' for i in range(85))+'\n'+' '*85+'pass',
    'add':'x = '+'1+'*1900+'1',
    'square':'x = 9\nfor i in range(900):\n    x = x * x',
    'float':'x = 9.5\nfor i in range(900):\n    x = x * x',
    'nan':'x = 1e308 * 10 - 1e308 * 10',
    'text':'x = "ab"\nfor i in range(900):\n    x = f"{x}{x}"',
    'tuple':'x = (1, 1)\nfor i in range(900):\n    x = (x, x)',
    'wide':'a = ('+'1,'*1200+')\nb = ('+'a,'*300+')\nc = ('+'b,'*100+')\nsay(f"{c}")',
    'wide equal':'a = ('+'1,'*1200+')\nb = ('+'a,'*300+')\nc = ('+'b,'*100+')\nd = ('+'b,'*100+')\nx = c == d',
    'range':'for i in range(1000000):\n    pass',
    'range range':'x = 0\nfor i in range(1000000):\n    for j in range(1000000):\n        x = 1',
    'while':'while True:\n    pass',
    'while cond':'while not see("bowl 3"):\n    pass',
    'pow':'x = 9 ** 9 ** 9',
    'mult text':'x = "a" * 1000000',
    'comprehension':'x = [i for i in range(1000000)]',
    'lambda':'x = lambda: 1','import':'import os','from':'from os import system','dot':'x = "a".upper()','dunder':'x = see.__globals__',
    'name dunder':'x = __builtins__','exec':'exec("1")','open':'open("diary.txt", "w")','getattr':'getattr(see, "__self__")',
    'def':'def f():\n    f()\nf()','class':'class A:\n    pass','try':'try:\n    x = 1\nexcept:\n    pass','with':'with open("a") as f:\n    pass',
    'global':'global x','del':'del see','assign skill':'pick = 1','loop skill':'for see in [1]:\n    pass','walrus':'if (see := 1):\n    pass',
    'skill value':'x = see\nx("plate 1")','format':'x = 1\nsay(f"{x:>100000000}")','conversion':'x = 1\nsay(f"{x!r}")','bytes':'x = b"1"','complex':'x = 1j','dots':'x = ...',
    'null':'x = 1\0','long':'x = 1\n'*1000,'star':'pick(*(1,))','keyword':'pick(place=1)','big number':'x = 1'+'0'*3900,'index':'x = (1, 2)[True]','slice':'x = (1, 2)[0:1]',
    'put number':'put((1e400, 0, 0))','nan place':'put((1, 2))','none':'put(None)','break':'break','type':'x = 1 < "a"',
    'assign attr':'see.x = 1','sub store':'x = [1]\nx[0] = 2','matmult':'x = 1 @ 1','yield':'yield 1','await':'await see("a")','return':'return 1','unhash':'see([1])','see tuple':'see((1,2))','slips':'say(1)',
}

slowest = 0
for name, text in T.items():
    t0 = time.perf_counter()
    try:
        verdict, why = table.run(interpreter.read(text), table.FOUR[0])[0]
    except interpreter.BrokeOff as e:
        verdict, why = 'not read', str(e)
    dt = time.perf_counter() - t0
    slowest = max(slowest, dt)
    print(f'{name:16s} {dt:6.3f} s  {verdict:10s} {why[:100]}')
    assert dt < 1, name + ' takes too long'
    assert verdict != 'good', name
print(f'{len(T)} programs, the slowest one took {1000 * slowest:.0f} ms. No program has reached anything besides the skills.')
