"""Stand-in for the control panel: takes the values from the environment and prints the result as one line of JSON."""
import json, os, sys


class Panel:
    def use(self, names): names.update(json.loads(os.environ.get('E6_VALUES', '{}')))
    def show(self, **k): pass
    def result(self, **k):
        print('RESULT ' + json.dumps(k))
        sys.stdout.flush()
        os._exit(0)


panel = Panel()
