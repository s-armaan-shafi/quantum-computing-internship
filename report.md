# Quantum Random Number Generator

**Name:** Armaan S, Alliance University

## Objective
Generate random numbers from 0 to 255 using superposition and measurement.

## Concepts
- **Qubit:** can be in a combination of the states 0 and 1.
- **Hadamard gate:** turns 0 into an equal superposition of 0 and 1.
- **Measurement:** gives 0 or 1, each with 50% probability.

## Method
1. Create 8 qubits, all starting in 0.
2. Apply a Hadamard gate to each.
3. Measure all qubits and read the 8 bits as a number.
4. Repeat 4096 times and plot the results.

## Results
[Paste the circuit, sample numbers, fraction of 1s and histogram.png from your run]

## Limitation
This runs on a classical simulator, so the numbers are pseudo-random. True quantum randomness needs real quantum hardware, where noise can also introduce bias.

## Applications
Cryptographic keys, scientific simulations and games.

## Conclusion
[Write 2-3 sentences on what you learned]
