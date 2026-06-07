import numpy as np
import matplotlib.pyplot as plt
import random
import csv
import os
from math import log10
from src.chaos_maps import LogisticMap, ChebyshevMap, SineMap
from src.permutation import generate_permutation, analyze_permutation

# 设置 matplotlib 中文字体（避免中文显示警告）
plt.rcParams['font.sans-serif'] = ['SimHei']   # 使用黑体
plt.rcParams['axes.unicode_minus'] = False     # 解决负号显示问题

def run_experiment(chaos_map, map_name, N_values, num_seeds=20, transient=1000):
    """
    对一种混沌映射进行批量实验
    参数:
        chaos_map: 混沌映射对象
        map_name: 字符串，用于文件名
        N_values: list of int，待测试的置换长度
        num_seeds: 每个 N 使用的随机种子数量
        transient: 暂态迭代次数
    返回:
        avg_log_orders: list of float，每个 N 对应的平均 log10(阶)
    """
    avg_log_orders = []
    for N in N_values:
        log_orders = []
        for seed_idx in range(num_seeds):
            # 使用随机初值，注意不同映射的取值范围不同
            if map_name == 'Chebyshev':
                # Chebyshev 范围 [-1,1]，避免边界 -1 和 1（不动点）
                x0 = random.uniform(-0.99, 0.99)
            else:
                # Logistic, Sine 范围 (0,1)
                x0 = random.uniform(0.01, 0.99)
            perm = generate_permutation(chaos_map, N, x0, transient)
            result = analyze_permutation(perm)
            order = result['total_order']
            log_order = log10(order)
            log_orders.append(log_order)
        avg_log = np.mean(log_orders)
        avg_log_orders.append(avg_log)
        print(f"{map_name}: N={N}, 平均 log10(阶) = {avg_log:.2f}")
    return avg_log_orders

def save_results_to_csv(filename, N_values, results_dict):
    """保存实验数据到 CSV"""
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['N'] + list(results_dict.keys()))
        for i, N in enumerate(N_values):
            row = [N] + [results_dict[name][i] for name in results_dict]
            writer.writerow(row)

def main():
    # 设置实验参数
    N_values = list(range(50, 1050, 50))   # N = 50, 100, ..., 1000
    num_seeds = 20
    transient = 1000

    # 定义三种映射（替换 Tent 为 Chebyshev）
    maps = {
        'Logistic': LogisticMap(mu=3.99),
        'Chebyshev': ChebyshevMap(k=4),
        'Sine': SineMap(mu=0.99)
    }

    results = {}
    for name, cmap in maps.items():
        print(f"\n开始实验: {name}")
        avg_logs = run_experiment(cmap, name, N_values, num_seeds, transient)
        results[name] = avg_logs

    # 保存原始数据到 CSV
    os.makedirs('results', exist_ok=True)
    save_results_to_csv('results/avg_log_orders.csv', N_values, results)

    # 绘图
    plt.figure(figsize=(10, 6))
    for name, avg_logs in results.items():
        plt.plot(N_values, avg_logs, marker='o', label=name)
    plt.xlabel('置换长度 N')
    plt.ylabel('平均 log10(循环阶)')
    plt.title('不同混沌映射生成的置乱表循环阶对比')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    # 保存图片
    plt.savefig('results/avg_log_orders.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == '__main__':
    # 设置随机种子以保证可重复性
    random.seed(42)
    np.random.seed(42)
    main()