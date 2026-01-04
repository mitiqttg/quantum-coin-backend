# quantum.py
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def flip_coin():
    # 1. Build
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)

    # 2. Run
    sim = AerSimulator()
    job = sim.run(qc, shots=1)
    result = job.result()
    counts = result.get_counts()

    # 3. Return Data (instead of printing)
    if '0' in counts:
        return "HEAD"
    else:
        return "TAIL"