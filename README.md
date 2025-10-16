# Mealy Machine Simulator
Mealy Machine Simulator is a Python application for modeling, simulating, and visualizing Mealy finite state machines. The project allows users to define states, input and output alphabets, transition and output tables, and to simulate the machine's behavior interactively.

## Features
- Interactive definition of states, input symbols, and output symbols
- Transition and output table creation via user input
- Step-by-step simulation of input strings, showing state transitions and outputs
- Clear tabular visualization of transitions and outputs
- No external dependencies, pure Python 3

## Getting Started

### Installation
Clone the repository or download the source code:

```bash
git clone https://github.com/BerraUgur/mealy-machine-simulator.git
cd mealy-machine-simulator
```

### Usage
Run the simulator:

```bash
python mealy.py
```

Follow the on-screen prompts to define your Mealy machine and simulate input strings.

## Input Format
You can define the machine interactively with the following format:

```
Q: {q0, q1, q2, ..., qN}
Σ = {a, b}
Γ = {0, 1}
```

## Example
Transition Table:

| Old State | After input a | After input b |
|-----------|--------------|--------------|
| q0        | q2/0         | q2/1         |
| q1        | q2/1         | q2/1         |
| q2        | q3/0         | q1/1         |
| q3        | q1/1         | q1/1         |

Simulation:

```
Input String:  a b a b
State:         q0 q2 q1 q2 q1
Output:        0  1  1  1  1
```

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
