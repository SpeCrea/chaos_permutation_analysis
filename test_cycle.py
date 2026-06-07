from src.permutation import decompose_permutation, cycle_length_stats, total_order

def test_known_permutation():
    # 测试1: 恒等置换 (0)(1)(2)...(N-1)
    N = 5
    identity = list(range(N))
    cycles = decompose_permutation(identity)
    stats = cycle_length_stats(cycles)
    print(f"恒等置换 cycles: {cycles}, 统计: {stats}, 阶: {total_order(cycles)}")
    # 应全是长度为1的圈，共N个
    assert stats[1] == N, "恒等置换错误"
    assert total_order(cycles) == 1

    # 测试2: 循环置换 [1,2,3,0] (长度为4的循环)
    cycle4 = [1, 2, 3, 0]
    cycles = decompose_permutation(cycle4)
    stats = cycle_length_stats(cycles)
    print(f"循环置换 cycles: {cycles}, 统计: {stats}, 阶: {total_order(cycles)}")
    assert cycles == [4]
    assert stats[4] == 1
    assert total_order(cycles) == 4

    # 测试3: 两个不相交循环: (0->2->0)和(1->3->1)
    # 置换表示为: perm[0]=2, perm[2]=0; perm[1]=3, perm[3]=1; 其余自环
    N = 4
    perm = [2, 3, 0, 1]
    cycles = decompose_permutation(perm)
    stats = cycle_length_stats(cycles)
    print(f"两个2-cycle置换 cycles: {cycles}, 统计: {stats}, 阶: {total_order(cycles)}")
    # 应有两个长度为2的循环
    assert sorted(cycles) == [2, 2]
    assert stats[2] == 2
    assert total_order(cycles) == 2

    # 测试4: 混合: 一个3-cycle + 一个2-cycle (N=5)
    # 例如 (0->1->2->0) 和 (3->4->3)
    perm = [1, 2, 0, 4, 3]
    cycles = decompose_permutation(perm)
    stats = cycle_length_stats(cycles)
    print(f"混合置换 cycles: {cycles}, 统计: {stats}, 阶: {total_order(cycles)}")
    assert sorted(cycles) == [2, 3]
    assert stats[2] == 1 and stats[3] == 1
    assert total_order(cycles) == 6

    print("所有循环分解测试通过！")

if __name__ == "__main__":
    test_known_permutation()