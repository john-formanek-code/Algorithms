from math import isclose
from NasobeniMatic import matmul_basic, matmul_blocked, matmul_strassen

def almost_eq(C, D, eps=1e-9):
    if len(C)!=len(D) or len(C[0])!=len(D[0]): return False
    for i in range(len(C)):
        for j in range(len(C[0])):
            if not isclose(C[i][j], D[i][j], rel_tol=1e-9, abs_tol=1e-9):
                return False
    return True

def test_small():
    A = [[1,2],[3,4]]
    B = [[5,6],[7,8]]
    ref = [[19,22],[43,50]]
    assert almost_eq(matmul_basic(A,B), ref)
    assert almost_eq(matmul_blocked(A,B,bs=1), ref)
    assert almost_eq(matmul_strassen(A,B,cutoff=1), ref)
