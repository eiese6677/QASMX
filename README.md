# QASMX

**QASMX (Quantum Assembly Extended)** 는 클래식 CPU와 양자 프로세서를 결합한 하이브리드 양자 컴퓨팅 어셈블리 언어이다.

QASMX 프로그램은 일반적인 CPU 명령어와 양자 회로 명령어를 하나의 언어에서 사용할 수 있다.

## Architecture

```
        QASMX Source
        (.qasmx)
             |
             v
          Lexer
             |
             v
          Parser
             |
             v
      Instruction List
             |
             v
            CPU
       +-------------+
       |             |
 Classical CPU    QPU
 Registers        Qiskit
 Memory           Circuit
```

---

# Syntax

기본 형식:

```asm
COMMAND ARG1 ARG2 ...
```

주석:

```asm
; 이것은 주석입니다
```

---

# Registers

QASMX는 기본적으로 4개의 클래식 레지스터를 제공한다.

| 레지스터 | 설명      |
| ---- | ------- |
| R0   | 범용 레지스터 |
| R1   | 범용 레지스터 |
| R2   | 범용 레지스터 |
| R3   | 범용 레지스터 |

예:

```asm
MOV R0 10
```

---

# Classical Instructions

## MOV

값을 레지스터에 저장한다.

Syntax:

```asm
MOV REGISTER VALUE
```

Example:

```asm
MOV R0 100
```

결과:

```
R0 = 100
```

---

## ADD

레지스터 값에 값을 더한다.

Syntax:

```asm
ADD REGISTER VALUE
```

Example:

```asm
MOV R0 10
ADD R0 5
```

결과:

```
R0 = 15
```

---

## SUB

레지스터 값에서 값을 뺀다.

Syntax:

```asm
SUB REGISTER VALUE
```

Example:

```asm
MOV R0 10
SUB R0 3
```

결과:

```
R0 = 7
```

---

# Memory Instructions

## STORE

레지스터 값을 메모리에 저장한다.

Syntax:

```asm
STORE ADDRESS REGISTER
```

Example:

```asm
MOV R0 42
STORE 0 R0
```

결과:

```
Memory[0] = 42
```

---

## LOAD

메모리 값을 레지스터로 가져온다.

Syntax:

```asm
LOAD REGISTER ADDRESS
```

Example:

```asm
LOAD R1 0
```

결과:

```
R1 = Memory[0]
```

---

# Flow Control

## Label

프로그램 위치에 이름을 붙인다.

Syntax:

```asm
LABEL:
```

Example:

```asm
LOOP:

ADD R0 1
```

---

## CMP

두 값을 비교한다.

Syntax:

```asm
CMP VALUE1 VALUE2
```

비교 결과는 CPU Flag에 저장된다.

Example:

```asm
CMP R0 10
```

동작:

```
R0 == 10 ?
```

---

## JMP

무조건 지정한 Label로 이동한다.

Syntax:

```asm
JMP LABEL
```

Example:

```asm
JMP LOOP
```

---

## JE

비교 결과가 참일 경우 이동한다.

Syntax:

```asm
JE LABEL
```

Example:

```asm
CMP R0 10
JE END
```

동작:

```
if R0 == 10:
    goto END
```

---

# Quantum Instructions

QASMX는 Qiskit 기반 Quantum Engine을 사용한다.

---

## QALLOC

양자 레지스터를 생성한다.

Syntax:

```asm
QALLOC NAME SIZE
```

Example:

```asm
QALLOC q 2
```

결과:

```
q[0]
q[1]
```

생성

---

## H

Hadamard Gate를 적용한다.

Syntax:

```asm
H QUBIT
```

Example:

```asm
H q[0]
```

결과:

```
|0> -> |+>
```

---

## X

Pauli-X Gate를 적용한다.

Syntax:

```asm
X QUBIT
```

Example:

```asm
X q[0]
```

동작:

```
|0> -> |1>
```

---

## CX

Controlled-NOT Gate를 적용한다.

Syntax:

```asm
CX CONTROL TARGET
```

Example:

```asm
CX q[0] q[1]
```

동작:

```
control = 1이면 target 반전
```

---

## MEASURE

양자 상태를 측정한다.

Syntax:

```asm
MEASURE
```

Example:

```asm
MEASURE
```

---

## RUN

양자 회로를 실행한다.

Syntax:

```asm
RUN
```

Example:

```asm
H q[0]
CX q[0] q[1]

RUN
```

결과:

```
{
 '00': 512,
 '11': 512
}
```

---

# Example Program

`bell.qasmx`

```asm
; Create Bell State

QALLOC q 2

H q[0]

CX q[0] q[1]

RUN
```

실행 결과:

```
00 ≈ 50%
11 ≈ 50%
```

---

# Instruction List

| 명령어     | 설명                |
| ------- | ----------------- |
| MOV     | 레지스터에 값 저장        |
| ADD     | 값 더하기             |
| SUB     | 값 빼기              |
| LOAD    | 메모리 읽기            |
| STORE   | 메모리 저장            |
| CMP     | 비교                |
| JMP     | 무조건 점프            |
| JE      | 조건 점프             |
| QALLOC  | 양자 레지스터 생성        |
| H       | Hadamard Gate     |
| X       | Pauli-X Gate      |
| CX      | Controlled-X Gate |
| MEASURE | 측정                |
| RUN     | 양자 회로 실행          |

---

# Future Features

예정 기능:

* CALL / RET 함수 호출
* Stack
* Binary executable format
* Debugger
* Quantum-Classical 데이터 교환
* Grover Algorithm Instruction
* Quantum Error Correction Instruction
