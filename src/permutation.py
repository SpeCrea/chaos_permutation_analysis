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