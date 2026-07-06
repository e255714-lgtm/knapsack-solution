import time

# 品物の重さ
weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]

# 品物の価値
values = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]

# ナップサック容量
capacity = 45

n = len(weights)

# ==========================
# 総当たり法
# ==========================

start = time.perf_counter()

max_value_bf = 0
best_combination_bf = []

for i in range(2 ** n):

    total_weight = 0
    total_value = 0
    selected = []

    for j in range(n):
        if (i >> j) & 1:
            total_weight += weights[j]
            total_value += values[j]
            selected.append(j + 1)

    if total_weight <= capacity and total_value > max_value_bf:
        max_value_bf = total_value
        best_combination_bf = selected.copy()

bf_time = time.perf_counter() - start

# ==========================
# 動的計画法
# ==========================

start = time.perf_counter()

dp = [[0] * (capacity + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    for w in range(capacity + 1):

        if weights[i - 1] > w:
            dp[i][w] = dp[i - 1][w]
        else:
            dp[i][w] = max(
                dp[i - 1][w],
                dp[i - 1][w - weights[i - 1]] + values[i - 1]
            )

max_value_dp = dp[n][capacity]

# 選んだ品物を復元
selected_dp = []
w = capacity

for i in range(n, 0, -1):
    if dp[i][w] != dp[i - 1][w]:
        selected_dp.append(i)
        w -= weights[i - 1]

selected_dp.reverse()

dp_time = time.perf_counter() - start

# ==========================
# 結果表示
# ==========================

print("===== 総当たり法 =====")
print("最大価値 :", max_value_bf)
print("選んだ品物 :", best_combination_bf)
print(f"処理時間 : {bf_time:.6f} 秒")

print()

print("===== 動的計画法 =====")
print("最大価値 :", max_value_dp)
print("選んだ品物 :", selected_dp)
print(f"処理時間 : {dp_time:.6f} 秒")
