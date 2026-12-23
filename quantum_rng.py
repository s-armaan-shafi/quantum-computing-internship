# Quantum Random Number Generator
# Install first:  pip install qiskit matplotlib
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

N_QUBITS = 8      # 8 bits gives numbers from 0 to 255
SHOTS = 4096

# 1. Build the circuit: Hadamard on every qubit, then measure
qc = QuantumCircuit(N_QUBITS)
qc.h(range(N_QUBITS))
qc.measure_all()
print(qc.draw(output="text"))

# 2. Run it on a simulator
result = StatevectorSampler().run([qc], shots=SHOTS).result()
bits = result[0].data.meas.get_bitstrings()
numbers = [int(b, 2) for b in bits]
print("First 10 random numbers:", numbers[:10])

# 3. Check fairness: fraction of 1s should be close to 0.5
ones = sum(b.count("1") for b in bits) / (SHOTS * N_QUBITS)
print(f"Fraction of 1s: {ones:.4f} (ideal 0.5)")

# 4. Plot the distribution
plt.hist(numbers, bins=32, range=(0, 256), edgecolor="black")
plt.axhline(SHOTS / 32, color="red", linestyle="--", label="Ideal uniform")
plt.xlabel("Random number")
plt.ylabel("Count")
plt.title("Quantum Random Number Generator")
plt.legend()
plt.savefig("histogram.png", dpi=150)
plt.show()

# 5. Real-world use: a 6-digit OTP and a 128-bit key (demonstration only)
def quantum_bits(n):
    out = ""
    while len(out) < n:
        res = StatevectorSampler().run([qc], shots=64).result()
        out += "".join(res[0].data.meas.get_bitstrings())
    return out[:n]

otp = 10**6
while otp >= 10**6:          # reject out-of-range values to avoid bias
    otp = int(quantum_bits(20), 2)
print(f"OTP: {otp:06d}")
print(f"128-bit key: {int(quantum_bits(128), 2):032x}")
