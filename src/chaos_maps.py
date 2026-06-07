import numpy as np
import math

class LogisticMap:
    """Logistic 映射 x_{n+1} = mu * x_n * (1 - x_n)"""
    def __init__(self, mu=3.99):
        assert 3.57 < mu <= 4.0, "mu 应在混沌区间 (3.57, 4]"
        self.mu = mu

    def next(self, x):
        return self.mu * x * (1 - x)

class ChebyshevMap:
    """Chebyshev 映射 x_{n+1} = cos(k * arccos(x_n))，k=4，定义域 [-1,1]"""
    def __init__(self, k=4):
        self.k = k

    def next(self, x):
        # 输入 x 范围 [-1, 1]
        return math.cos(self.k * math.acos(x))

class SineMap:
    """Sine 映射 x_{n+1} = mu * sin(pi * x_n)"""
    def __init__(self, mu=0.99):
        assert 0.87 < mu <= 1.0, "mu 应在混沌区间 (0.87, 1]"
        self.mu = mu

    def next(self, x):
        return self.mu * np.sin(np.pi * x)