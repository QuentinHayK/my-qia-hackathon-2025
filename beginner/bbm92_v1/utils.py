import random as rnd

from netqasm.sdk.qubit import Qubit, QubitMeasureBasis


def measure_rnd(qubit: Qubit):
    basis = QubitMeasureBasis.X if rnd.randint(0, 1) else QubitMeasureBasis.Z
    if basis == QubitMeasureBasis.X:
        qubit.H()

    return basis, qubit.measure()


def sift(
    node_bases: list[QubitMeasureBasis],
    peer_bases: list[QubitMeasureBasis],
    outcomes: [],
) -> list:
    return [
        outcome
        for (node_basis, peer_basis, outcome) in zip(node_bases, peer_bases, outcomes)
        if node_basis == peer_basis
    ]


def calculate_qber(node_bits: list, peer_bits: list) -> float:
    counter = 0
    for node_bit, peer_bit in zip(node_bits, peer_bits):
        counter += node_bit != peer_bit

    return counter / len(node_bit)


def future2str(futures: list) -> str:
    return "".join([str(int(f)) for f in futures])


def bases2str(bases: list) -> str:
    return "".join(["X" if base == QubitMeasureBasis.X else "Z" for base in bases])
