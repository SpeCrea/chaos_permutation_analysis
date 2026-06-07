import math
from collections import Counter

def decompose_permutation(perm):
    """
    分解置换为不相交循环
    参数:
        perm: list[int], 长度为 N, perm[i] 表示原位置 i 映射到的新位置
    返回:
        cycles: list[list[int]]，每个循环的节点列表（可选，暂不返回节点）
        cycle_lengths: list[int]，各循环的长度
    """
    n = len(perm)
    visited = [False] * n
    cycle_lengths = []
    
    for i in range(n):
        if not visited[i]:
            # 开始一个新的循环
            cur = i
            length = 0
            while not visited[cur]:
                visited[cur] = True
                cur = perm[cur]
                length += 1
            if length > 0:
                cycle_lengths.append(length)
    return cycle_lengths

def cycle_length_stats(cycle_lengths):
    """
    统计循环圈长度分布
    参数:
        cycle_lengths: list[int]
    返回:
        dict: 长度 -> 该长度的循环个数
    """
    return dict(Counter(cycle_lengths))

def total_order(cycle_lengths):
    """
    计算总循环阶 = lcm(所有循环长度)
    对于大N，可能产生非常大的整数，Python可以处理
    """
    if not cycle_lengths:
        return 1
    # 使用 math.lcm 逐步计算（Python 3.9+）
    result = 1
    for length in cycle_lengths:
        result = math.lcm(result, length)
    return result

def generate_permutation(chaos_map, N, x0, transient=1000):
    """
    使用混沌映射生成一个长度为 N 的置乱表（置换）
    参数:
        chaos_map: 混沌映射对象，有 next(x) 方法
        N: 置换长度
        x0: 初始值 (0,1)
        transient: 暂态迭代次数，消除初值敏感性
    返回:
        perm: list[int], 长度为 N, perm[i] 表示原位置 i 的元素移动到的目标位置
              例如 perm[0]=2 表示第0个元素被移动到位置2
    """
    x = x0
    for _ in range(transient):
        x = chaos_map.next(x)

    values = []
    for _ in range(N):
        x = chaos_map.next(x)
        values.append(x)

    sorted_indices = sorted(range(N), key=lambda i: values[i])

    perm = [0] * N
    for new_pos, old_idx in enumerate(sorted_indices):
        perm[old_idx] = new_pos
    return perm

def analyze_permutation(perm):
    """
    对置换进行完整分析
    返回:
        dict: 包含 cycles, stats, order
    """
    cycles = decompose_permutation(perm)
    stats = cycle_length_stats(cycles)
    order = total_order(cycles)
    return {
        "cycle_lengths": cycles,
        "length_counts": stats,
        "total_order": order
    }