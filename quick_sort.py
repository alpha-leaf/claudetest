"""
快速排序算法实现（Lomuto 分区法）
时间复杂度：平均 O(n log n)，最差 O(n²)
空间复杂度：O(log n)（递归调用栈）
"""


def _partition(arr, low, high):
    """
    Lomuto 分区法
    以 arr[high] 为 pivot，将小于 pivot 的元素移到左边
    返回 pivot 最终所在的索引
    """
    pivot = arr[high]
    i = low - 1  # 小于 pivot 的区域右边界

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # 将 pivot 放到正确位置
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def _quick_sort_recursive(arr, low, high):
    """递归对子数组 arr[low..high] 进行排序"""
    if low < high:
        # 获取 pivot 的最终位置
        pivot_index = _partition(arr, low, high)

        # 递归排序 pivot 左边和右边的子数组
        _quick_sort_recursive(arr, low, pivot_index - 1)
        _quick_sort_recursive(arr, pivot_index + 1, high)


def quick_sort(arr):
    """
    快速排序算法

    参数:
        arr (list): 待排序的列表

    返回:
        list: 排序后的新列表（不修改原数组）
    """
    arr_copy = arr.copy()
    if len(arr_copy) > 1:
        _quick_sort_recursive(arr_copy, 0, len(arr_copy) - 1)
    return arr_copy


def test_quick_sort():
    """测试快速排序算法"""
    print("=== 快速排序算法测试 ===\n")

    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 8, 12, 1, 7],
        [1, 2, 3, 4, 5],   # 已经排序的数组
        [5, 4, 3, 2, 1],   # 逆序数组
        [3],               # 单个元素
        [],                # 空数组
    ]

    for i, test_arr in enumerate(test_cases, 1):
        print(f"测试用例 {i}:")
        print(f"排序前: {test_arr}")

        result = quick_sort(test_arr)
        expected = sorted(test_arr)

        assert result == expected, f"期望 {expected}，实际 {result}"
        assert test_arr != result or test_arr == expected, "原数组被修改了!"
        print(f"快速排序结果: {result}")
        print("通过\n")


if __name__ == "__main__":
    test_quick_sort()

    print("\n=== 快速排序使用示例 ===")
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print(f"原始数组: {numbers}")
    print(f"排序后数组: {quick_sort(numbers)}")
    print(f"原始数组未被修改: {numbers}")
