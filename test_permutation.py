from src.chaos_maps import LogisticMap, TentMap, SineMap
from src.permutation import generate_permutation

def test_small_N():
    log_map = LogisticMap(mu=3.99)
    perm = generate_permutation(log_map, N=3, x0=0.3, transient=10)
    print("Logistic N=3 置换表:", perm)
    assert sorted(perm) == list(range(3))

    tent_map = TentMap()
    perm = generate_permutation(tent_map, N=4, x0=0.7, transient=10)
    print("Tent N=4 置换表:", perm)
    assert sorted(perm) == list(range(4))

    sine_map = SineMap(mu=0.99)
    perm = generate_permutation(sine_map, N=5, x0=0.2, transient=10)
    print("Sine N=5 置换表:", perm)
    assert sorted(perm) == list(range(5))

    print("所有测试通过！")

if __name__ == "__main__":
    test_small_N()