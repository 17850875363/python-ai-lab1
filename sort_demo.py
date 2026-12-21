# -*- coding: utf-8 -*-
"""任务1.4：AI（千问）根据注释生成的排序代码"""

# 请生成一个冒泡排序函数 bubble_sort，接收整数列表，按升序排序并返回新列表，
# 不修改原列表；要求包含早停优化（某一轮没有发生交换则提前结束），
# 并用若干测试用例（含空列表、重复元素、已排序、逆序）验证正确性。

def bubble_sort(nums):
    """冒泡排序（带早停优化）。

    参数:
        nums: 待排序的整数列表
    返回:
        升序排列的新列表（不修改原列表）
    时间复杂度: 最坏 O(n^2)，最好 O(n)（已有序时早停）
    """
    result = list(nums)  # 拷贝，避免修改原列表
    n = len(result)
    for i in range(n - 1):
        swapped = False
        # 每轮把当前未排序部分的最大值“冒泡”到末尾
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:  # 本轮无交换说明已有序，提前结束
            break
    return result


if __name__ == "__main__":
    cases = [
        [],                       # 空列表
        [5],                      # 单元素
        [3, 1, 2, 3, 1],          # 含重复元素
        [1, 2, 3, 4, 5],          # 已排序
        [9, 7, 5, 3, 1],          # 逆序
        [64, -2, 0, 15, 8, -7],   # 含负数
    ]
    all_ok = True
    for case in cases:
        original = list(case)
        got = bubble_sort(case)
        ok = got == sorted(case) and case == original
        all_ok = all_ok and ok
        print(f"输入: {original} -> 输出: {got}  {'通过' if ok else '失败'}")
    print("全部测试通过！" if all_ok else "存在失败用例！")
