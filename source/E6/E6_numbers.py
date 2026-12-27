"""Numbers of lecture E6 that need no robot -> E6/E6_numbers.json. Every number on a slide that is called "own calculation" is here.
    python3 E6/E6_numbers.py            all but the time measurements
    python3 E6/E6_numbers.py times      measures what a check costs on this computer (nothing else should run)"""
import hashlib, hmac, json, os, re, statistics as st, subprocess, sys, time, zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
FILE = ROOT + '/E6/E6_numbers.json'
J = json.load(open(FILE)) if os.path.exists(FILE) else {}

# ---- one message, two kinds of seals (E6.3)
KEY = hashlib.sha256(b'key of tablet-1 in the lecture').digest()  # only an example: a real key comes from secrets.token_bytes(32)
right, wrong = 'tablet-1;418;0.450;0.120', 'tablet-1;418;0.650;0.120'
mac = lambda t: hmac.new(KEY, t.encode(), hashlib.sha256).hexdigest()
J['seal'] = {n: dict(text=t, crc=f'{zlib.crc32(t.encode()):08x}', hmac=mac(t), bytes=len(t)) for n, t in (('right', right), ('one digit changed', wrong))}
a, b = (int(J['seal'][n]['hmac'], 16) for n in J['seal'])
J['seal']['different bits of 256'] = bin(a ^ b).count('1')

# ---- a new battery (E6.3, exercise 7): our tablet has sent about 10,200 messages and starts again with 1
J['battery'] = dict(last_number=10200, per_second=10, minutes_until_accepted=10200 / 10 / 60)

# ---- small signature (E6.G4)
p, q, e, d = 3, 11, 3, 7
n = p * q
assert (e * d) % ((p - 1) * (q - 1)) == 1
m = 5  # the message
s = pow(m, d, n)
J['rsa'] = dict(n=n, e=e, d=d, message=m, seal=s, check=pow(s, e, n), power=m**d, times=m**d // n, power2=s**e, times2=s**e // n, changed_message_passes=pow(s, e, n) == 6,
                all_come_back=all(pow(pow(k, d, n), e, n) == k for k in range(n)))
J['rsa']['steps'] = [pow(m, k, n) for k in range(1, d + 1)]

# ---- the window of numbers (E6.G6): highest number 418, window 8
top, size = 418, 8
seen = {418, 417, 415, 414, 412, 411}
J['window'] = dict(top=top, size=size, seen=sorted(seen), accept_416=416 > top - size and 416 not in seen, accept_415=415 > top - size and 415 not in seen, accept_409=409 > top - size)

# ---- time stamps (E6.G6): clocks that differ, and the allowed age
J['stamp'] = dict(allowed_age_s=0.3, travel_s=0.02, clock_error_s=0.5, looks_like_s=0.52)
J['mavlink'] = dict(years_of_48_bits=2**48 * 10e-6 / 3600 / 24 / 365.25)

# ---- a record in which every line carries the fingerprint of the line before (E6.G11)
lines = ['14:02:11  tablet-7 refused', '14:02:12  cart calls a person', '14:03:40  stop accepted', '14:20:05  new key for tablet-1']  # exactly the lines of the picture


def chain(ls):
    h, out = '0' * 64, []
    for l in ls:
        h = hashlib.sha256((h + l).encode()).hexdigest()
        out.append(h[:8])
    return out


J['chain'] = dict(lines=lines, right=chain(lines), second_line_changed=chain([lines[0], '14:02:12  all quiet'] + lines[2:]))

# ---- bytes on the radio (E6.G8): 20 commands per second
J['bytes'] = dict(text=len(right), hmac=32, hmac_short=16, ed25519=64, mavlink_signature=13, per_second_text=20 * len(right), per_second_with_hmac=20 * (len(right) + 32))

# ---- reporting times in the Cyber Resilience Act (E6.6)
J['record'] = dict(bytes_per_line=80, lines_per_second=10, MB_per_day=80 * 10 * 86400 / 1e6)

# ---- when does the robot call a person? 20 messages in 2 s, noise damages 2% of them (E6.G11), independent of each other. 8 hours have 14,400 intervals of 2 s.
# This compares limits. The cart itself uses a moving window and calls only once in a run
from math import comb

at_least = lambda k, n=20, q=0.02: sum(comb(n, i) * q**i * (1 - q) ** (n - i) for i in range(k, n + 1))
J['alarm'] = {str(k): dict(chance=at_least(k), intervals_in_8_hours=14400 * at_least(k), delay_s=k / 10) for k in (2, 3, 4, 5, 10)}

# ---- days until dates, seen from 27 December 2026
from datetime import date

J['days'] = {k: (v - date(2026, 12, 27)).days for k, v in dict(machinery=date(2027, 1, 20), cra=date(2027, 12, 11)).items()}


# ---- what a check costs: middle value, smallest and largest of 15 rounds
def per_call(f, k=20000, rounds=15):
    t = []
    for _ in range(rounds):
        a = time.perf_counter()
        for _ in range(k):
            f()
        t.append((time.perf_counter() - a) / k * 1e6)
    return round(st.median(t), 3), round(min(t), 3), round(max(t), 3)


if sys.argv[1:] == ['times']:
    m24, m44k = right.encode(), os.urandom(44000)
    J['times_us'] = {
        'python crc32, 24 bytes': per_call(lambda: zlib.crc32(m24)),
        'python hmac, 24 bytes': per_call(lambda: hmac.new(KEY, m24, hashlib.sha256).digest()),
        'python hmac, 44,000 bytes': per_call(lambda: hmac.new(KEY, m44k, hashlib.sha256).digest(), 2000),
    }
    sign, check, gcm = [], [], []  # the program openssl counts for two seconds; nine rounds, because other programs may run at the same time
    for _ in range(9):
        out = subprocess.run(['openssl', 'speed', '-seconds', '2', 'ed25519'], capture_output=True, text=True)
        r = re.search(r'Ed25519\)\s+([\d.]+)s\s+([\d.]+)s\s+([\d.]+)\s+([\d.]+)', out.stdout)
        sign.append(1e6 / float(r[3])), check.append(1e6 / float(r[4]))
        out = subprocess.run(['openssl', 'speed', '-seconds', '2', '-bytes', '44000', '-evp', 'aes-256-gcm'], capture_output=True, text=True)
        gcm.append(44000 / (float(re.search(r'AES-256-GCM\s+([\d.]+)k', out.stdout, re.I)[1]) * 1000) * 1e6)
    for name, v in (('openssl ed25519 sign', sign), ('openssl ed25519 check', check), ('openssl aes-256-gcm, 44,000 bytes', gcm)):
        J['times_us'][name] = round(st.median(v), 1), round(min(v), 1), round(max(v), 1)
    J['times_on'] = dict(openssl=subprocess.run(['openssl', 'version'], capture_output=True, text=True).stdout.split('(')[0].strip(), python=sys.version.split()[0], processor=subprocess.run(['sysctl', '-n', 'machdep.cpu.brand_string'], capture_output=True, text=True).stdout.strip())

json.dump(J, open(FILE, 'w'), indent=1, ensure_ascii=False)
print(json.dumps(J, indent=1, ensure_ascii=False))
