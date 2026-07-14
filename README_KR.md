# QASMX

[🇺🇸 English README](README.md)

**QASMX (Quantum Assembly Extended)** 는 양자 컴퓨팅과 고전 컴퓨팅을 결합한 하이브리드 어셈블리 언어 및 가상 머신입니다.

QASMX는 일반적인 CPU 구조와 Qiskit 기반 양자 회로 실행 엔진을 하나의 명령어 체계로 통합합니다.

주요 기능:

- 어셈블리 스타일 문법
- 가상 CPU
- 레지스터 기반 연산
- 메모리 시스템
- 스택 기반 함수 호출
- 조건 분기
- 양자 회로 명령어
- 바이너리 실행 파일 포맷
- CLI 빌드/실행 도구

---

# 구조

```

```
             QASMX 소스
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

      +-----------------------+

      |     Classical CPU     |
      |                       |
      | Registers             |
      | Memory                |
      | Stack                 |
      | Flow Control          |

      +-----------------------+

                   |

      +-----------------------+

      |    Quantum Engine     |
      |                       |
      | Qubit Register        |
      | Quantum Gates         |
      | Measurement           |

      +-----------------------+
```

````

---

# 설치

개발 모드 설치:

```bash
pip install -e .
````

설치 후:

```bash
qasmx
```

명령어 사용 가능.

---

# CLI 사용법

## 빌드

QASMX 소스를 바이너리 파일로 변환:

```bash
qasmx build program.qasmx
```

생성:

```
program.qxb
```

---

## 실행

바이너리 실행:

```bash
qasmx run program.qxb
```

---

# 기본 문법

형식:

```asm
COMMAND ARG1 ARG2 ...
```

주석:

```asm
; 주석
```

---

# 레지스터

## 일반 레지스터

| 레지스터 | 설명      |
| ---- | ------- |
| R0   | 범용 레지스터 |
| R1   | 범용 레지스터 |
| R2   | 범용 레지스터 |
| R3   | 범용 레지스터 |

---

## 특수 레지스터

| 레지스터 | 설명       |
| ---- | -------- |
| PC   | 프로그램 카운터 |
| SP   | 스택 포인터   |
| BP   | 베이스 포인터  |

---

# Operand 시스템

QASMX는 명령어 인자를 Operand 객체로 관리합니다.

지원 타입:

| 타입        | 예시   |
| --------- | ---- |
| Register  | R0   |
| Immediate | 100  |
| Label     | LOOP |
| Qubit     | q[0] |

---

# 기본 명령어

## MOV

값 이동.

형식:

```asm
MOV 목적지 값
```

예:

```asm
MOV R0 10
```

결과:

```
R0 = 10
```

---

## ADD

덧셈.

예:

```asm
ADD R0 20
```

또는:

```asm
ADD R0 R1
```

---

## SUB

뺄셈.

예:

```asm
SUB R0 5
```

---

# 메모리 명령어

## LOAD

메모리에서 값 읽기:

```asm
LOAD R0 0
```

---

## STORE

메모리에 저장:

```asm
STORE 0 R0
```

---

# 분기 명령어

## Label

점프 위치 지정:

```asm
LOOP:
```

---

## CMP

비교:

```asm
CMP R0 10
```

비교 결과를 CPU Flag에 저장합니다.

---

## JMP

무조건 점프:

```asm
JMP LOOP
```

---

## JE

같으면 점프:

```asm
CMP R0 10

JE SUCCESS
```

---

# 함수

QASMX는 스택 기반 함수 호출을 지원합니다.

---

## CALL

함수 호출:

```asm
CALL FUNCTION
```

---

## RET

함수 반환:

```asm
RET
```

---

예:

```asm
MOV R0 10

CALL ADD_VALUE


HALT


ADD_VALUE:

ADD R0 20

RET
```

결과:

```
R0 = 30
```

---

# 스택 명령어

## PUSH

값 저장:

```asm
PUSH R0
```

---

## POP

값 가져오기:

```asm
POP R1
```

---

# Stack Frame

## ENTER

함수 지역 공간 생성:

```asm
ENTER 2
```

---

## LEAVE

스택 프레임 제거:

```asm
LEAVE
```

---

# 양자 명령어

QASMX는 Qiskit을 이용해 양자 회로를 실행합니다.

---

# QALLOC

큐비트 생성:

형식:

```asm
QALLOC 이름 개수
```

예:

```asm
QALLOC q 2
```

생성:

```
q[0]
q[1]
```

---

# H 게이트

Hadamard 게이트:

```asm
H q[0]
```

상태:

[
|0\rangle
\rightarrow
\frac{|0\rangle+|1\rangle}{\sqrt2}
]

---

# X 게이트

Pauli-X 게이트:

```asm
X q[0]
```

변환:

```
|0> → |1>
```

---

# CX 게이트

Controlled-NOT:

```asm
CX q[0] q[1]
```

---

# QRUN

양자 회로 실행:

```asm
QRUN
```

기존 `RUN`과 구분되며, 양자 실행 전용 명령입니다.

---

# MEASURE

측정 결과를 클래식 레지스터에 저장:

형식:

```asm
MEASURE 큐비트 레지스터
```

예:

```asm
MEASURE q[0] R0
```

결과:

```
R0 = 0 또는 1
```

---

# HALT

CPU 종료:

```asm
HALT
```

---

# 예제: Bell State

```asm
QALLOC q 2


H q[0]

CX q[0] q[1]


QRUN


HALT
```

결과:

```
00 ≈ 50%

11 ≈ 50%
```

---

# 바이너리 실행 파일

QASMX는 `.qxb` 바이너리 포맷을 지원합니다.

실행 흐름:

```
.qasmx

   |

Assembler

   |

.qxb

   |

Loader

   |

CPU VM
```

바이너리에 포함되는 정보:

* Opcode
* Operand 타입
* Operand 값
* Label 정보

---

# 현재 구현 상태

완료:

* Lexer
* Parser
* Instruction 구조
* Operand 시스템
* 가상 CPU
* 레지스터
* 메모리
* 스택
* 함수 호출
* 조건 분기
* 양자 명령어
* 양자 측정
* QXB 바이너리 포맷
* CLI 빌드/실행

---

# 앞으로 추가할 기능

예정:

* 디버거
* Disassembler
* 최적화 패스
* 개선된 Quantum Memory
* 양자 알고리즘 명령어
* 오류 정정 기능
* 실제 양자 하드웨어 백엔드 지원