# QASMX

[🇰🇷 한국어 README](README_KR.md)

**QASMX (Quantum Assembly Extended)** is a hybrid quantum-classical assembly language and virtual machine.

QASMX combines a classical CPU architecture with a quantum execution engine based on Qiskit.

It provides:

- Assembly-like syntax
- Virtual CPU
- Registers and memory
- Stack-based function calls
- Quantum circuit instructions
- Binary executable format
- Command line tools

---

# Architecture

             QASMX Source
                (.qasmx)

                   |
                   v

              Assembler

                   |
                   v

                (.qxb)

                   |
                   v

               Loader

                   |
                   v

                CPU VM

          +----------------+

          | Classical CPU  |
          |                |
          | Registers      |
          | Memory         |
          | Stack          |
          | Flow Control   |

          +----------------+

                   |

          +----------------+

          | Quantum Engine |
          |                |
          | Qubit Register |
          | Gates          |
          | Measurement    |

          +----------------+

---

# Installation

Development mode:

```bash
pip install -e .
````

After installation:

```bash
qasmx
```

---

# CLI

## Build

Compile QASMX source into binary:

```bash
qasmx build program.qasmx
```

Output:

```
program.qxb
```

---

## Run

Execute binary program:

```bash
qasmx run program.qxb
```

---

# Syntax

Basic format:

```asm
COMMAND ARG1 ARG2 ...
```

Comments:

```asm
; comment
```

---

# Registers

## General Registers

| Register | Description     |
| -------- | --------------- |
| R0       | General purpose |
| R1       | General purpose |
| R2       | General purpose |
| R3       | General purpose |

---

## Special Registers

| Register | Description     |
| -------- | --------------- |
| SP       | Stack Pointer   |
| BP       | Base Pointer    |
| PC       | Program Counter |

---

# Operand System

QASMX supports multiple operand types.

## Immediate

```asm
MOV R0 10
```

Value:

```
10
```

---

## Register

```asm
ADD R0 R1
```

Uses:

```
R1 value
```

---

## Label

```asm
JMP LOOP
```

---

## Qubit

```asm
H q[0]
```

---

# Classical Instructions

---

## MOV

Move value.

Syntax:

```asm
MOV REGISTER VALUE
```

Example:

```asm
MOV R0 100
```

Result:

```
R0 = 100
```

---

## ADD

Addition.

Syntax:

```asm
ADD DEST SOURCE
```

Examples:

```asm
ADD R0 10
```

or

```asm
ADD R0 R1
```

---

## SUB

Subtraction.

Examples:

```asm
SUB R0 5
```

or

```asm
SUB R0 R1
```

---

# Memory Instructions

## LOAD

Load from memory.

```asm
LOAD R0 0
```

---

## STORE

Store to memory.

```asm
STORE 0 R0
```

---

# Flow Control

## Label

Create jump target.

```asm
LOOP:
```

---

## CMP

Compare values.

```asm
CMP R0 10
```

Sets CPU flag.

---

## JMP

Unconditional jump.

```asm
JMP LOOP
```

---

## JE

Jump if equal.

```asm
CMP R0 10
JE SUCCESS
```

---

# Functions

QASMX supports stack based function calls.

---

## CALL

Call function.

```asm
CALL FUNCTION
```

---

## RET

Return.

```asm
RET
```

---

Example:

```asm
MOV R0 10

CALL ADD_VALUE


HALT


ADD_VALUE:

ADD R0 20

RET
```

Result:

```
R0 = 30
```

---

# Stack Instructions

## PUSH

Push value.

```asm
PUSH R0
```

---

## POP

Pop value.

```asm
POP R1
```

---

# Stack Frame

## ENTER

Create function stack frame.

Syntax:

```asm
ENTER SIZE
```

Example:

```asm
ENTER 2
```

Creates two local variables.

---

## LEAVE

Destroy stack frame.

```asm
LEAVE
```

---

# Quantum Instructions

QASMX uses Qiskit as its quantum backend.

---

## QALLOC

Allocate qubits.

Syntax:

```asm
QALLOC NAME SIZE
```

Example:

```asm
QALLOC q 2
```

Creates:

```
q[0]
q[1]
```

---

## H

Hadamard gate.

```asm
H q[0]
```

Creates superposition.

[
|0\rangle \rightarrow
\frac{|0\rangle+|1\rangle}{\sqrt2}
]

---

## X

Pauli-X gate.

```asm
X q[0]
```

Changes:

```
|0> -> |1>
```

---

## CX

Controlled NOT gate.

```asm
CX q[0] q[1]
```

---

## QRUN

Execute quantum circuit.

```asm
QRUN
```

---

## MEASURE

Measure qubit into classical register.

Syntax:

```asm
MEASURE QUBIT REGISTER
```

Example:

```asm
MEASURE q[0] R0
```

Result:

```
R0 = 0 or 1
```

---

## HALT

Stop CPU execution.

```asm
HALT
```

---

# Example

Bell State:

```asm
QALLOC q 2


H q[0]

CX q[0] q[1]


QRUN


HALT
```

Expected result:

```
00 ≈ 50%

11 ≈ 50%
```

---

# Binary Format

QASMX programs can be compiled into:

```
.qxb
```

format.

Flow:

```
.qasmx

   |

Assembler

   |

.qxb

   |

Loader

   |

CPU
```

The binary contains:

* Opcode
* Operand type
* Operand value
* Label information

---

# Project Status

Implemented:

* Lexer
* Parser
* Instruction system
* Operand system
* Virtual CPU
* Registers
* Memory
* Stack
* Function calls
* Conditional jumps
* Quantum instructions
* Quantum measurement
* Binary executable format
* CLI tools

---

# Future Features

Planned:

* Debugger
* Disassembler
* Optimizer
* Better quantum memory model
* Quantum algorithm instructions
* Error correction instructions
* Hardware quantum backend support