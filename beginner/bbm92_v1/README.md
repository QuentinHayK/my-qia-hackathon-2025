My implementation of BBM92 between Alice and Bob where they communicate directly.

## Restriction
Only 2 qubits sent by 2 qubits

## Benchmark
For each fidelity of EPR pairs:
- EPR pairs sent: 256
- Verification ratio: 50.0 %
- Error tolerance: 25.0 %
- Number of run: 100

| EPR Fidelity (%) | Mean QBER (%) | Mean length raw key | Safe connection (%) | Mean length secured key |
| --- | --- | --- | --- | --- |
| 50 | 22.4 | 129.9 | 0 | 0 |
| 60 | 16.41 | 127.44 | 0 | 0 |
| 70 | 12.34 | 127.73 | 0 | 0 |
| 80 | 9.07 | 129.21 | 0 | 0 |
| 90 | 4.47 | 127.39 | 1 | 63 |
| 91 | 3.9 | 126.86 | 2 | 65.5 |
| 92 | 3.64 | 127.95 | 3 | 66.67 |
| 93 | 3.28 | 127.26 | 2 | 59 |
| 94 | 2.56 | 128.82 | 9 | 61.33 |
| 95 | 2.29 | 128.12 | 7 | 61.29 |
| 96 | 1.49 | 128.83 | 30 | 62.87 |
| 97 | 1.26 | 128.47 | 31 | 62.94 |
| 98 | 0.86 | 128.23 | 42 | 64.05 |
| 99 | 0.43 | 129.61 | 65 | 64.65 |
| 100 | 0 | 127.43 | 100 | 63.48 |

The mean raw key length is around 128 bits.
Each part chooses randomly between two bases (X or Z). The probability to get the same basis is of 50% that halves the size of the key on average.

Due to the verification ratio (50 %), the mean length of secured key is halved too. 

The percentage of secured key increase exponantialy from 90%.
96% fidelity is needed for having secured key almost one-third of the time and 99% fidelity for having half of the time.

BBM92 is highly sensitive to the EPR pairs fidelity and need a almost-perfect fidelity (> 96%) to be usable.
