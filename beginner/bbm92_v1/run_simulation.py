from application import AliceProgram, BobProgram

from squidasm.run.stack.config import StackNetworkConfig
from squidasm.run.stack.run import run
# from squidasm.sim.stack.common import LogManager

# Set log level
# LogManager.set_log_level("DEBUG")

EPR_PAIR_NUMBER = 256
VERIFICATION_RATIO = 0.5
ERROR_THRESHOLD = 0.25
N_RUN = 100

epr_fidelities = [50, 60, 70, 80, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]

print(
    f"For {EPR_PAIR_NUMBER} EPR pairs sent, a verification ratio of "
    f"{VERIFICATION_RATIO * 100}% and a error tolerance of {ERROR_THRESHOLD * 100}%"
)

for fidelity in epr_fidelities:
    # import network configuration from file
    cfg = StackNetworkConfig.from_file(f"./configs/config_fid_{fidelity}.yaml")

    # Initialize protocol programs
    alice_program = AliceProgram(EPR_PAIR_NUMBER, VERIFICATION_RATIO, ERROR_THRESHOLD)
    bob_program = BobProgram(EPR_PAIR_NUMBER, VERIFICATION_RATIO, ERROR_THRESHOLD)

    # Map each network node to its corresponding protocol program
    programs = {"Alice": alice_program, "Bob": bob_program}

    # Run the simulation
    results_alice, results_bob = run(
        config=cfg,
        programs=programs,
        num_times=N_RUN,
    )

    mean_len_raw_key = sum([res["raw_key"]["length"] for res in results_alice]) / N_RUN
    n_safe_co = (
        sum([res["secured_key"]["secured"] for res in results_alice]) / N_RUN * 100
    )
    mean_qber = sum([res["qber"] for res in results_alice]) / N_RUN
    mean_len_sec_key = 0
    n = 0
    for res in results_alice:
        if res["secured_key"]["secured"]:
            mean_len_sec_key += res["secured_key"]["length"]
            n += 1

    if n != 0:
        mean_len_sec_key /= n

    print(f"Fidelity of EPR pairs: {fidelity}%")
    print(f"\tMean Quantum Bit Error rate: {mean_qber}")
    print(f"\tMean length of raw key: {mean_len_raw_key}")
    print(f"\tNumber of safe connection: {n_safe_co}%")
    print(f"\tMean length of secured key: {mean_len_sec_key}")
