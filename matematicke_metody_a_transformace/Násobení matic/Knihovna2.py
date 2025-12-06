import torch
A_t = torch.randn(m, k, device="cuda")
B_t = torch.randn(k, n, device="cuda")
C_t = A_t @ B_t             # využije cuBLAS na GPU
