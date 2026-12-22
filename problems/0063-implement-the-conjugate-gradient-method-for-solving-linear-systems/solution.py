import torch



def euclidean_norm(v: torch.Tensor) -> torch.Tensor:
    return torch.sqrt(torch.sum(v ** 2))



def conjugate_gradient(A: torch.Tensor, b: torch.Tensor, n: int, x0: torch.Tensor = None, tol: float = 1e-8) -> torch.Tensor:
    """
    Solve the system Ax = b using the Conjugate Gradient method.

    :param A: Symmetric positive-definite matrix (torch.Tensor)
    :param b: Right-hand side vector (torch.Tensor)
    :param n: Maximum number of iterations
    :param x0: Initial guess for solution (default is zero vector)
    :param tol: Convergence tolerance
    :return: Solution vector x as torch.Tensor
    """
    A = torch.as_tensor(A, dtype=torch.float64)
    b = torch.as_tensor(b, dtype=torch.float64)
    shape1, shape2 = A.shape
    # zeros matris yaradir
    # zeros_like bize vector yaradir
    # uje vector yaradacayiqsa onda b ile eynidir shape
    if x0 is None:
        x0 = torch.zeros_like((b))
    # Finding residual
    residual = b - A @ x0
    # @ -> matrix multiplication 
    # Direction 
    p0 = residual
    
    
    # Evklid norm -> vektorun uzunlugu
    evklid_norm = euclidean_norm(residual)
    
    if evklid_norm < tol:
        return x0
        
    rk = residual
    pk = p0
    xk = x0
    graph_rk = []
    graph_rk.append(rk)
    graph_pk = []
    graph_pk.append(pk)
    bettak = torch.zeros_like(b)
    i = 0
    while i<n:
        alpha = (rk.T @ rk) / (A @ pk.T @ pk)
        xk = xk + alpha * pk
        rk = rk - alpha * (A @ pk) 
        graph_rk.append(rk)
        graph_pk.append(pk)
        if euclidean_norm(rk) < tol:
            return xk
    
        bettak = (graph_rk[-1].T @ graph_rk[-1]) / (graph_rk[-2].T @ graph_rk[-2])
        pk = rk + bettak * pk
        i += 1
    return xk
    
    
    
    
    
    
    
    
    