from typing import List

Matrix = List[List[float]]

def matmul_basic(A: Matrix, B: Matrix) -> Matrix:
    m, k = len(A), (len(A[0]) if A else 0)
    k2, n = len(B), (len(B[0]) if B else 0)
    if k != k2:
        raise ValueError(f"Incompatible shapes: {m}x{k} * {k2}x{n}")
    C = [[0.0] * n for _ in range(m)]
    # ikj pořadí – lepší cache než ijk
    for i in range(m):
        Ai = A[i]
        for t in range(k):
            a = Ai[t]
            Bt = B[t]
            ct = C[i]
            for j in range(n):
                ct[j] += a * Bt[j]
    return C

def matmul_blocked(A: Matrix, B: Matrix, bs: int = 64) -> Matrix:
    m, k = len(A), (len(A[0]) if A else 0)
    k2, n = len(B), (len(B[0]) if B else 0)
    if k != k2:
        raise ValueError(f"Incompatible shapes: {m}x{k} * {k2}x{n}")
    C = [[0.0] * n for _ in range(m)]
    for ii in range(0, m, bs):
        for tt in range(0, k, bs):
            for jj in range(0, n, bs):
                i_max, t_max, j_max = min(ii+bs, m), min(tt+bs, k), min(jj+bs, n)
                for i in range(ii, i_max):
                    Ai = A[i]
                    Ci = C[i]
                    for t in range(tt, t_max):
                        a = Ai[t]
                        Bt = B[t]
                        for j in range(jj, j_max):
                            Ci[j] += a * Bt[j]
    return C

def _pad_pow2(M: Matrix) -> Matrix:
    n = max(len(M), len(M[0]))
    p = 1
    while p < n:
        p <<= 1
    out = [[0.0]*p for _ in range(p)]
    for i in range(len(M)):
        row = M[i]
        for j in range(len(row)):
            out[i][j] = row[j]
    return out

def _add(X: Matrix, Y: Matrix) -> Matrix:
    n = len(X)
    return [[X[i][j] + Y[i][j] for j in range(n)] for i in range(n)]

def _sub(X: Matrix, Y: Matrix) -> Matrix:
    n = len(X)
    return [[X[i][j] - Y[i][j] for j in range(n)] for i in range(n)]

def _split(M: Matrix):
    n = len(M); h = n//2
    A11 = [row[:h] for row in M[:h]]
    A12 = [row[h:] for row in M[:h]]
    A21 = [row[:h] for row in M[h:]]
    A22 = [row[h:] for row in M[h:]]
    return A11, A12, A21, A22

def _join(C11, C12, C21, C22) -> Matrix:
    h = len(C11); n = 2*h
    C = [[0.0]*n for _ in range(n)]
    for i in range(h):
        C[i][:h] = C11[i]
        C[i][h:] = C12[i]
        C[h+i][:h] = C21[i]
        C[h+i][h:] = C22[i]
    return C

def matmul_strassen(A: Matrix, B: Matrix, cutoff: int = 64) -> Matrix:
    # čtvercové matice – jinak pad na mocninu 2 a oříznutí
    nA, mA = len(A), (len(A[0]) if A else 0)
    nB, mB = len(B), (len(B[0]) if B else 0)
    if mA != nB:
        raise ValueError(f"Incompatible shapes: {nA}x{mA} * {nB}x{mB}")
    k = max(nA, mA, nB, mB)
    # vyrob čtverec p×p
    A2 = _pad_pow2(A) if (nA != mA or nA & (nA-1)) else A
    B2 = _pad_pow2(B) if (nB != mB or nB & (nB-1)) else B
    n = len(A2)

    def rec(X, Y):
        n = len(X)
        if n <= cutoff:
            return matmul_blocked(X, Y, bs=64)
        A11, A12, A21, A22 = _split(X)
        B11, B12, B21, B22 = _split(Y)
        M1 = rec(_add(A11, A22), _add(B11, B22))
        M2 = rec(_add(A21, A22), B11)
        M3 = rec(A11, _sub(B12, B22))
        M4 = rec(A22, _sub(B21, B11))
        M5 = rec(_add(A11, A12), B22)
        M6 = rec(_sub(A21, A11), _add(B11, B12))
        M7 = rec(_sub(A12, A22), _add(B21, B22))
        C11 = _add(_sub(_add(M1, M4), M5), M7)
        C12 = _add(M3, M5)
        C21 = _add(M2, M4)
        C22 = _add(_sub(_add(M1, M3), M2), M6)
        return _join(C11, C12, C21, C22)

    C2 = rec(A2, B2)
    # Ořízni zpět na m×n
    C = [row[:mB] for row in C2[:nA]]
    return C
