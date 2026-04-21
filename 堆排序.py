# -*- coding: utf-8 -*-
"""
@Time    : 2023/12/15 16:31
@Author  : robert
@File    : 堆排序.py
           堆排序是一种利用二叉堆数据结构的排序算法，它利用堆的性质（父节点的值总是大于或等于子节点的值，
           或者父节点的值总是小于或等于子节点的值）来实现排序。以下是一个简单的 Python 堆排序的实现，带有逐行注释：
"""


def heapify(arr, n, i):
    largest = i  # 初始化最大值的索引
    left_child = 2 * i + 1
    right_child = 2 * i + 2

    # 检查左子节点是否存在且大于根节点
    if left_child < n and arr[left_child] > arr[largest]:
        largest = left_child

    # 检查右子节点是否存在且大于根节点
    if right_child < n and arr[right_child] > arr[largest]:
        largest = right_child

    # 如果最大值的索引发生变化，交换根节点和最大值节点，并递归调整子树
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    n = len(arr)

    # 构建最大堆
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # 依次将最大值移动到末尾并重新调整堆
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # 交换根节点和当前最后一个节点
        heapify(arr, i, 0)  # 调整堆

    return arr


if __name__ == "__main__":
    li = [3, 4, 2, 8, 9, 5, 1]
    print("排序前序列为:", li)
    print("排序后序列为:", heap_sort(li))
