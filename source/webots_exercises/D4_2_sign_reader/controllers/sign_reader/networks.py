"""The same trained network in three formats: 576 inputs, 128 and 128 hidden neurons, 3 answers.

You do not need to change this file. The files *.bin contain the weights: look at their sizes.
"""
import os
import struct
from array import array
from operator import mul

SIZES = (576, 128, 128, 3)
ANSWERS = ("left", "right", "no sign")
FOLDER = os.path.dirname(os.path.abspath(__file__))
MULTIPLICATIONS = sum(a * b for a, b in zip(SIZES, SIZES[1:]))          # 90,496


def load(name):
    with open(os.path.join(FOLDER, name + "_network.bin"), "rb") as file:
        return file.read()


def best(scores):
    return ANSWERS[scores.index(max(scores))]


class Ordinary:
    """Weights with 32 or 8 bits. Every connection is one multiplication and one addition."""

    def __init__(self, name):
        data, at, self.layers = load(name), 0, []
        self.size = len(data)
        for n, m in zip(SIZES, SIZES[1:]):
            step = 1.0
            if name == "int8":
                step, at = struct.unpack_from("<f", data, at)[0], at + 4
            code, width = ("b", 1) if name == "int8" else ("f", 4)
            rows = [array(code, data[at + i * n * width:at + (i + 1) * n * width]) for i in range(m)]
            at += n * m * width
            self.layers.append((step, rows, array("f", data[at:at + 4 * m])))
            at += 4 * m

    def __call__(self, picture):
        values = [1 if c == "1" else -1 for c in f"{picture:0576b}"]
        for i, (step, rows, biases) in enumerate(self.layers):
            values = [step * sum(map(mul, row, values)) + b for row, b in zip(rows, biases)]
            if i < 2:
                values = [v if v > 0 else 0.0 for v in values]
        return best(values)


class Binary:
    """Weights and activations with 1 bit. A row of weights is one long whole number."""

    def __init__(self, neuron):
        data, at, self.neuron, self.layers = load("binary"), 0, neuron, []
        self.size = len(data)
        for i, (n, m) in enumerate(zip(SIZES, SIZES[1:])):
            rows = []
            for _ in range(m):
                weights = int.from_bytes(data[at:at + n // 8], "big")
                at += n // 8
                extra = struct.unpack_from("<H", data, at) if i < 2 else struct.unpack_from("<ff", data, at)
                at += 2 if i < 2 else 8
                rows.append((weights, extra))
            self.layers.append((n, rows))

    def __call__(self, picture):
        x = picture
        for n, rows in self.layers[:2]:
            y = 0
            for weights, (threshold,) in rows:
                y = y << 1 | self.neuron(x, weights, n, threshold)
            x = y
        n, rows = self.layers[2]                      # the last layer keeps its counts, no threshold
        return best([a * (n - bin(x ^ w).count("1")) + b for w, (a, b) in rows])
