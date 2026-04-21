# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/15 16:31
@Author  : robert
@File    : 基数排序.py

"""


def counting_sort(arr, exp):
    n = len(arr)

    output = [0] * n  # 存储排序结果的数组
    count = [0] * 10  # 存储计数的数组，因为每个位的值范围是 0 到 9

    # 计算每个位上数字的频率
    for i in range(n):
        index = arr[i] // exp
        count[index % 10] += 1

    # 累加计数数组，以确定每个数字在输出数组中的位置
    for i in range(1, 10):
        count[i] += count[i - 1]

    # 构建输出数组，注意要从原始数组的末尾开始遍历，以保持稳定性
    i = n - 1
    while i >= 0:
        index = arr[i] // exp
        output[count[index % 10] - 1] = arr[i]
        count[index % 10] -= 1
        i -= 1

    # 将排序结果复制回原始数组
    for i in range(n):
        arr[i] = output[i]


def radix_sort(arr):
    # 寻找最大值确定最大位数
    max_num = max(arr)
    exp = 1

    # 通过每个位数进行计数排序
    while max_num // exp > 0:
        counting_sort(arr, exp)
        exp *= 10  # 移到下一个位数

    return arr


if __name__ == "__main__":
    li = [3, 4, 2, 8, 9, 5, 1]
    print("排序前序列为:", li)
    print("排序后序列为:", radix_sort(li))
