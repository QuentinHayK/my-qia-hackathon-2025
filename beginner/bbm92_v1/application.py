from squidasm.sim.stack.program import Program, ProgramContext, ProgramMeta
from utils import measure_rnd, sift, calculate_qber

KEY_LENGTH = 256
VERIFICATION_RATIO = 0.5
ERROR_THRESHOLD = 0.25


class AliceProgram(Program):
    NODE_NAME = "Alice"
    PEER_BOB = "Bob"

    def __init__(
        self, n: int = 256, verif_ratio: float = 0.5, err_thresh: float = 0.25
    ):
        super().__init__()
        self.n = n
        self.verification_ratio = verif_ratio
        self.error_threshold = err_thresh

    @property
    def meta(self) -> ProgramMeta:
        return ProgramMeta(
            name=f"program_{self.NODE_NAME}",
            csockets=[self.PEER_BOB],
            epr_sockets=[self.PEER_BOB],
            max_qubits=2,
        )

    def run(self, context: ProgramContext):
        # get classical sockets
        csocket_bob = context.csockets[self.PEER_BOB]
        # get EPR sockets
        epr_socket_bob = context.epr_sockets[self.PEER_BOB]
        # get connection to QNPU
        connection = context.connection

        outcomes = []
        bases = []
        for i in range(KEY_LENGTH):
            # set-up phase
            epr_qubit = epr_socket_bob.create_keep()[0]

            # measurement phase
            basis, outcome = measure_rnd(epr_qubit)
            yield from connection.flush()
            bases.append(basis)
            outcomes.append(int(outcome))

        # Sifting
        csocket_bob.send(bases)
        bob_bases = yield from csocket_bob.recv()
        raw_key = sift(bases, bob_bases, outcomes)
        len_raw_key = len(raw_key)

        # Secure
        shared_bits = str(raw_key[: int(len_raw_key * VERIFICATION_RATIO)])
        csocket_bob.send(shared_bits)
        bob_bits = yield from csocket_bob.recv()
        err = calculate_qber(shared_bits, bob_bits)

        return {
            "qber": err,
            "raw_key": {"length": len_raw_key, "bitstring": raw_key[:]},
            "secured_key": {
                "secured": err < ERROR_THRESHOLD,
                "length": int(len_raw_key * (1 - VERIFICATION_RATIO)),
                "bitstring": raw_key[int(len_raw_key * VERIFICATION_RATIO) :],
            },
        }


class BobProgram(Program):
    NODE_NAME = "Bob"
    PEER_ALICE = "Alice"

    def __init__(
        self, n: int = 256, verif_ratio: float = 0.5, err_thresh: float = 0.25
    ):
        super().__init__()
        self.n = n
        self.verification_ratio = verif_ratio
        self.error_threshold = err_thresh

    @property
    def meta(self) -> ProgramMeta:
        return ProgramMeta(
            name=f"program_{self.NODE_NAME}",
            csockets=[self.PEER_ALICE],
            epr_sockets=[self.PEER_ALICE],
            max_qubits=2,
        )

    def run(self, context: ProgramContext):
        # get classical sockets
        csocket_alice = context.csockets[self.PEER_ALICE]
        # get EPR sockets
        epr_socket_alice = context.epr_sockets[self.PEER_ALICE]
        # get connection to QNPU
        connection = context.connection

        outcomes = []
        bases = []
        for i in range(KEY_LENGTH):
            # set-up phase
            epr_qubit = epr_socket_alice.recv_keep()[0]
            yield from connection.flush()

            # measurement phase
            basis, outcome = measure_rnd(epr_qubit)
            yield from connection.flush()
            bases.append(basis)
            outcomes.append(int(outcome))

        # Sifting
        csocket_alice.send(bases)
        alice_bases = yield from csocket_alice.recv()
        raw_key = sift(bases, alice_bases, outcomes)
        len_raw_key = len(raw_key)

        # Secure
        shared_bits = str(raw_key[: int(len_raw_key * VERIFICATION_RATIO)])
        csocket_alice.send(shared_bits)
        alice_bits = yield from csocket_alice.recv()
        err = calculate_qber(shared_bits, alice_bits)

        return {
            "qber": err,
            "raw_key": {"length": len_raw_key, "bitstring": raw_key},
            "secured_key": {
                "secured": err < ERROR_THRESHOLD,
                "length": int(len_raw_key * (1 - VERIFICATION_RATIO)),
                "bitstring": raw_key[int(len_raw_key * VERIFICATION_RATIO) :],
            },
        }
