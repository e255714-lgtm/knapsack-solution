# 品物の重さ
weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]

# 品物の価値
values = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]

# ナップサックの容量
capacity = 45

n = len(weights)

max_value = 0
best_combination = []

# すべての組み合わせを調べる
for i in range(2 ** n):

    total_weight = 0
    total_value = 0
    selected = []

    # 各品物を入れるか調べる
    for j in range(n):
        if (i >> j) & 1:
            total_weight += weights[j]
            total_value += values[j]
            selected.append(j + 1)

    # 容量以内なら最大価値を更新
    if total_weight <= capacity:
        if total_value > max_value:
            max_value = total_value
            best_combination = selected

print("最大価値:", max_value)
print("選んだ品物:", best_combination)