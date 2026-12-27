"""How long is one trip to a data centre and back, from this laptop? 300 trips to each place, one per second.

    .venv/bin/python D4/D4_part2_way_to_the_cloud.py

Method: the time to open a TCP connection (one small packet out, one back). It contains the Wi-Fi, the line to the provider, the line to
the data centre and back, but no calculation. The addresses are the public ones of the AWS regions; nothing else is sent. The connection is
closed at once. The Wi-Fi router is measured in the same second with ping, to see its share.
Result: D4/D4_part2_way_to_the_cloud.json. The numbers are valid for one connection in Türkiye on one night, not for robots in general."""

import json, math, os, re, socket, subprocess, time

HERE = os.path.dirname(os.path.abspath(__file__))
PLACES = {'Frankfurt': 'ec2.eu-central-1.amazonaws.com', 'Virginia (USA)': 'ec2.us-east-1.amazonaws.com'}
N = 300


def trip(ip):
    s = socket.socket()
    s.settimeout(3)
    a = time.perf_counter()
    try:
        s.connect((ip, 443))
        return (time.perf_counter() - a) * 1e3
    except OSError:
        return None
    finally:
        s.close()


def ping(ip):
    m = re.search(r'time=([\d.]+)', subprocess.run(['ping', '-c', '1', '-t', '2', ip], capture_output=True, text=True).stdout)
    return float(m[1]) if m else None


def summary(x):
    ok = sorted(v for v in x if v is not None)
    p = lambda q: round(ok[math.ceil(q * len(ok)) - 1], 1)               # nearest rank: number 990 of 1,000, number 297 of 300
    return dict(trips=len(x), lost=len(x) - len(ok), median=p(0.5), p90=p(0.9), p99=p(0.99), slowest=round(ok[-1], 1), fastest=round(ok[0], 1), over_100=sum(v > 100 for v in ok))


if __name__ == '__main__':
    router = re.search(r'gateway: (\S+)', subprocess.run(['route', '-n', 'get', 'default'], capture_output=True, text=True).stdout)[1]
    ip = {k: socket.gethostbyname(h) for k, h in PLACES.items()}
    T = {k: [] for k in ['Wi-Fi router', *PLACES]}
    for i in range(N):
        a = time.time()
        T['Wi-Fi router'].append(ping(router))
        for k in PLACES:
            T[k].append(trip(ip[k]))
        time.sleep(max(0, 1 - (time.time() - a)))
    J = dict(date=time.strftime('%d %B %Y, %H:%M'), **{k: summary(v) for k, v in T.items()})
    J['all'] = {k: [None if v is None else round(v, 1) for v in x] for k, x in T.items()}
    json.dump(J, open(HERE + '/D4_part2_way_to_the_cloud.json', 'w'))
    for k in T:
        print(k, J[k])
