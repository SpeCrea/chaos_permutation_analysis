import numpy as np

class LogisticMap:
    """Logistic 映射 x_{n+1} = mu * x_n * (1 - x_n)"""
    def __init__(self, mu=3.99):
        assert 3.57 < mu <= 4.0, "mu 应在混沌区间 (3.57, 4]"
        self.mu = mu

    def next(self, x):
        return self.mu * x * (1 - x)

class TentMap:
    """Tent 映射（标准形式，无参数）"""
    def next(self, x):
        if x < 0.5:
            return 2 * x
        else:
            return 2 * (1 - x)

class SineMap:
    """Sine 映射 x_{n+1} = mu * sin(pi * x_n)"""
    def __init__(self, mu=0.99):
        assert 0.87 < mu <= 1.0, "mu 应在混沌区间 (0.87, 1]"
        self.mu = mu

    def next(self, x):
        return self.mu * np.sin(np.pi * x)